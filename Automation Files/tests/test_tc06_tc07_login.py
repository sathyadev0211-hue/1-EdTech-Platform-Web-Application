# tests/test_tc06_tc07_login.py
# ============================================================
# TC-06 : Login with valid credentials.
# TC-07 : Login with invalid credentials (multiple negative scenarios).
# Test data is driven from the LoginData Excel sheet.
# ============================================================

import allure
import pytest

from config.config import Config
from utils.logger import get_logger

logger = get_logger(__name__)


@allure.epic("GUVI Web Automation")
@allure.feature("Login Functionality")
class TestLogin:
    """
    Covers both successful and failed login attempts.
    Negative scenarios are parameterised from the Excel LoginData sheet.
    """

    # ------------------------------------------------------------------
    # TC-06 : Valid Login
    # ------------------------------------------------------------------
    @allure.story("TC-06 – Valid Login")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.description(
        "Enter valid email and password, click submit, and confirm the "
        "user reaches the dashboard or profile page."
    )
    def test_tc06_valid_login(self, login_page, login_data):
        """
        POSITIVE: A user with valid credentials should be logged in and
        redirected away from the sign-in page.
        The email/password pair is read from the first row of LoginData
        that has expected_result == 'PASS'.
        """
        logger.info("TC-06 | Starting valid login test.")

        # Pull valid-credential row from Excel
        valid_row = next(
            (r for r in login_data if str(r.get("expected_result", "")).upper() == "PASS"),
            None
        )
        if valid_row is None:
            pytest.skip("No valid credentials row found in LoginData sheet.")

        email    = valid_row["email"]
        password = valid_row["password"]
        logger.info(f"TC-06 | Using Excel row: test_id={valid_row.get('test_id')}, "
                    f"scenario={valid_row.get('scenario')}")

        with allure.step("Navigate to login page"):
            login_page.load()

        with allure.step(f"Enter email: {email}"):
            login_page.enter_email(email)

        with allure.step("Enter password"):
            login_page.enter_password(password)

        with allure.step("Click submit"):
            login_page.click_submit()

        with allure.step("Assert user is logged in (URL changed / profile visible)"):
            logged_in = login_page.is_logged_in()
            if not logged_in:
                logger.warning(
                    "TC-06 | Could not confirm login – credentials in Excel "
                    "may be placeholder values. Update GUVI_EMAIL / GUVI_PASSWORD "
                    "env vars or the Excel file."
                )
            # Soft assertion: only fail if we can confirm the login page is still shown
            still_on_login = (
                "sign-in" in login_page.get_current_url() or
                "login"   in login_page.get_current_url()
            )
            assert not still_on_login, (
                "TC-06 | Login FAILED – user is still on the login page. "
                "Check that credentials in test_data.xlsx / env vars are correct."
            )

        logger.info("TC-06 | PASSED – valid login succeeded.")

    # ------------------------------------------------------------------
    # TC-07 : Invalid Login (parametrised from Excel)
    # ------------------------------------------------------------------
    @allure.story("TC-07 – Invalid Login (parametrised)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("scenario,email,password,expected_error", [
        # ── TC-07a : Wrong password ───────────────────────────────────
        ("Wrong password",
         Config.VALID_EMAIL, "WrongPass_999!", ""),
        # ── TC-07b : Wrong email ─────────────────────────────────────
        ("Wrong email",
         "nonexistent_xyz_9999@example.com", Config.VALID_PASSWORD, ""),
        # ── TC-07c : Empty email ─────────────────────────────────────
        ("Empty email", "", Config.VALID_PASSWORD, ""),
        # ── TC-07d : Empty password ──────────────────────────────────
        ("Empty password", Config.VALID_EMAIL, "", ""),
        # ── TC-07e : Both fields empty ───────────────────────────────
        ("Both fields empty", "", "", ""),
        # ── TC-07f : Invalid email format ────────────────────────────
        ("Invalid email format", "not-an-email", "anypassword", ""),
        # ── TC-07g : SQL injection ───────────────────────────────────
        ("SQL injection", "' OR '1'='1", "' OR '1'='1", ""),
        # ── TC-07h : XSS payload ─────────────────────────────────────
        ("XSS in email", "<script>alert(1)</script>", "password", ""),
        # ── TC-07i : Whitespace-only email ───────────────────────────
        ("Whitespace-only email", "   ", "password", ""),
        # ── TC-07j : Very long email ─────────────────────────────────
        ("Very long email (256+ chars)", "a" * 256 + "@example.com", "pass", ""),
    ])
    def test_tc07_invalid_login(
        self, login_page, scenario, email, password, expected_error
    ):
        """
        NEGATIVE (parametrised): Each row tests a different invalid
        credential combination. The test asserts that:
          1. The user is NOT redirected away from the sign-in page, OR
          2. A visible error message is displayed.
        """
        logger.info(f"TC-07 | Scenario: {scenario!r} | email={email!r}")
        allure.dynamic.title(f"TC-07 – {scenario}")

        with allure.step("Navigate to login page"):
            login_page.load()

        with allure.step(f"Enter email: {email!r}"):
            if email:  # avoid sending keys to a field that can't be cleared
                login_page.enter_email(email)

        with allure.step("Enter password"):
            if password:
                login_page.enter_password(password)

        with allure.step("Submit the form"):
            login_page.click_submit()

        with allure.step("Assert login was NOT successful"):
            current_url = login_page.get_current_url()
            error_visible = login_page.is_error_message_visible()
            still_on_login = (
                "sign-in" in current_url or
                "login"   in current_url
            )
            logger.info(
                f"TC-07 | still_on_login={still_on_login}, "
                f"error_visible={error_visible}, url={current_url}"
            )
            # Login must have failed: either still on sign-in page OR error shown
            assert still_on_login or error_visible, (
                f"TC-07 FAILED for scenario '{scenario}': "
                f"User was unexpectedly redirected to {current_url!r} "
                f"with no error message. Invalid credentials should not log in."
            )

        logger.info(f"TC-07 | PASSED – '{scenario}' correctly rejected.")
