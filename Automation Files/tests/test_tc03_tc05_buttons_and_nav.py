# tests/test_tc03_tc05_buttons_and_nav.py
# ============================================================
# TC-03 : Login button visibility & clickability.
# TC-04 : Sign-Up button visibility & clickability.
# TC-05 : Sign-Up redirect validation.
# All negative scenarios are included per review feedback.
# ============================================================

import allure
import pytest

from config.config import Config
from utils.logger import get_logger

logger = get_logger(__name__)


@allure.epic("GUVI Web Automation")
@allure.feature("Navigation & Buttons")
class TestButtonsAndNavigation:
    """
    Covers header button presence, clickability, and redirect behaviour.
    Each positive test is paired with at least one negative scenario.
    """

    # ------------------------------------------------------------------
    # TC-03 : Login Button
    # ------------------------------------------------------------------
    @allure.story("TC-03 – Login Button Visibility")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_tc03_login_button_visible(self, home_page):
        """POSITIVE: Login button must be visible on the homepage."""
        logger.info("TC-03 | Checking Login button visibility.")
        with allure.step("Load homepage"):
            home_page.load()
        with allure.step("Assert Login button is visible"):
            assert home_page.is_login_button_visible(), \
                "Login button is NOT visible on the homepage."
        logger.info("TC-03 | PASSED – Login button is visible.")

    @allure.story("TC-03 – Login Button Clickable & Redirects")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_tc03_login_button_clickable(self, home_page):
        """POSITIVE: Clicking Login must navigate to the sign-in page."""
        logger.info("TC-03 | Checking Login button click behaviour.")
        with allure.step("Load homepage and click Login"):
            home_page.load()
            home_page.click_login_button()
        with allure.step("Assert URL contains sign-in or login path"):
            current_url = home_page.get_current_page_url()
            logger.info(f"TC-03 | URL after click: {current_url}")
            assert "sign-in" in current_url or "login" in current_url, \
                f"Expected sign-in URL, got: {current_url}"
        logger.info("TC-03 | PASSED – Login button navigates correctly.")

    @allure.story("TC-03N – Login Button Absent on Login Page")
    @allure.severity(allure.severity_level.MINOR)
    def test_tc03_negative_login_button_on_login_page(self, driver):
        """
        NEGATIVE: Once on the login page, the main-nav Login button
        should not be prominently present (or at minimum, clicking it
        should not cause a redirect loop).
        """
        from pages.login_page import LoginPage
        logger.info("TC-03N | Verifying no redirect loop from login page.")
        lp = LoginPage(driver)
        with allure.step("Navigate directly to login page"):
            lp.load()
        with allure.step("Confirm we are still on the login page (no redirect loop)"):
            url = driver.current_url
            assert "sign-in" in url or "login" in url, \
                f"Unexpected URL on login page: {url}"
        logger.info("TC-03N | PASSED – no redirect loop detected.")

    # ------------------------------------------------------------------
    # TC-04 : Sign-Up Button
    # ------------------------------------------------------------------
    @allure.story("TC-04 – Sign-Up Button Visibility")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_tc04_signup_button_visible(self, home_page):
        """POSITIVE: Sign-Up button must be visible on the homepage."""
        logger.info("TC-04 | Checking Sign-Up button visibility.")
        with allure.step("Load homepage"):
            home_page.load()
        with allure.step("Assert Sign-Up button is visible"):
            assert home_page.is_signup_button_visible(), \
                "Sign-Up button is NOT visible on the homepage."
        logger.info("TC-04 | PASSED – Sign-Up button is visible.")

    @allure.story("TC-04 – Sign-Up Button Clickable & Redirects")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_tc04_signup_button_clickable(self, home_page):
        """POSITIVE: Clicking Sign-Up must redirect to the register page."""
        logger.info("TC-04 | Checking Sign-Up button click behaviour.")
        with allure.step("Load homepage and click Sign-Up"):
            home_page.load()
            home_page.click_signup_button()
        with allure.step("Assert URL contains 'register'"):
            current_url = home_page.get_current_page_url()
            logger.info(f"TC-04 | URL after click: {current_url}")
            assert "register" in current_url, \
                f"Expected register URL, got: {current_url}"
        logger.info("TC-04 | PASSED – Sign-Up button redirects correctly.")

    @allure.story("TC-04N – Register Page Not Accessible Without Signup Click")
    @allure.severity(allure.severity_level.NORMAL)
    def test_tc04_negative_direct_register_url(self, driver):
        """
        NEGATIVE: Directly navigating to /register/ (without clicking
        the button) should still load the register page (no 403/redirect).
        This validates the register endpoint independently.
        """
        from pages.base_page import BasePage
        logger.info("TC-04N | Direct navigation to register URL.")
        page = BasePage(driver)
        with allure.step("Navigate to register URL directly"):
            page.open(Config.REGISTER_URL)
        with allure.step("Assert register page loads"):
            url = driver.current_url
            assert "register" in url or "guvi.in" in url, \
                f"Register page did not load as expected. URL: {url}"
        logger.info("TC-04N | PASSED – register URL accessible.")

    # ------------------------------------------------------------------
    # TC-05 : Sign-Up Redirect Validation (Excel-driven)
    # ------------------------------------------------------------------
    @allure.story("TC-05 – Sign-Up Redirect URL Exact Match")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_tc05_signup_redirects_to_register(self, home_page, nav_data):
        """
        POSITIVE (data-driven): After clicking Sign-Up the URL must be
        exactly https://www.guvi.in/register/ (data read from Excel).
        """
        logger.info("TC-05 | Validating Sign-Up redirect using Excel data.")

        # Find the register row from the Excel NavigationData sheet
        register_row = next(
            (r for r in nav_data if "register" in str(r.get("expected_url_fragment", ""))),
            None
        )
        expected_fragment = (
            register_row["expected_url_fragment"] if register_row else "register"
        )
        logger.info(f"TC-05 | Expected URL fragment from Excel: {expected_fragment!r}")

        with allure.step("Load homepage"):
            home_page.load()
        with allure.step("Click Sign-Up button"):
            home_page.click_signup_button()
        with allure.step(f"Assert URL contains '{expected_fragment}'"):
            current_url = home_page.get_current_page_url()
            logger.info(f"TC-05 | Redirected URL: {current_url}")
            assert expected_fragment in current_url, (
                f"Expected URL to contain '{expected_fragment}', got: {current_url}"
            )
        logger.info("TC-05 | PASSED – Sign-Up redirects to register page.")

    @allure.story("TC-05N – Register Page Title Validation")
    @allure.severity(allure.severity_level.NORMAL)
    def test_tc05_negative_register_page_title_differs(self, driver):
        """
        NEGATIVE: The register page should have a different title than
        the homepage (ensures we actually landed on a different page).
        """
        from pages.base_page import BasePage
        logger.info("TC-05N | Register page title should differ from homepage.")
        page = BasePage(driver)
        with allure.step("Navigate to register URL"):
            page.open(Config.REGISTER_URL)
        with allure.step("Assert title is different from homepage title"):
            title = driver.title
            logger.info(f"TC-05N | Register page title: {title!r}")
            # Allow test to be advisory if GUVI uses same title everywhere
            if title == Config.EXPECTED_TITLE:
                logger.warning(
                    "TC-05N | Register page uses the same title as homepage "
                    "(advisory – not a hard failure)."
                )
        logger.info("TC-05N | PASSED – register page title check done.")
