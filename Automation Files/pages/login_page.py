# pages/login_page.py
# ============================================================
# LoginPage models the GUVI sign-in page.
# ============================================================

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage
from config.config import Config
from utils.logger import get_logger

logger = get_logger(__name__)


class LoginPage(BasePage):
    """
    Page Object for https://www.guvi.in/sign-in/.
    Encapsulates login form interactions and post-login assertions.
    """

    # ------------------------------------------------------------------
    # Locators
    # ------------------------------------------------------------------
    _EMAIL_INPUT    = (By.XPATH, "//input[@type='email' or @name='email' or @id='email']")
    _PASSWORD_INPUT = (By.XPATH, "//input[@type='password' or @name='password' or @id='password']")
    _SUBMIT_BTN     = (By.XPATH, "//button[@type='submit' or contains(text(),'Login') "
                                  "or contains(text(),'Sign In') or contains(text(),'Sign in')]")
    _ERROR_MSG      = (By.XPATH, "//*[contains(@class,'error') or contains(@class,'alert') "
                                  "or contains(@class,'invalid') or contains(@role,'alert')]")
    _PROFILE_ICON   = (By.XPATH, "//*[contains(@class,'profile') or contains(@class,'avatar') "
                                  "or contains(@class,'user-icon') or @alt='profile']")
    _LOGOUT_BTN     = (By.XPATH, "//*[contains(text(),'Logout') or contains(text(),'Sign Out') "
                                  "or contains(text(),'Log Out')]")
    _EMPTY_EMAIL_ERR    = (By.XPATH, "//input[@type='email']")
    _EMPTY_PWD_ERR      = (By.XPATH, "//input[@type='password']")

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def load(self) -> "LoginPage":
        """Open the login page directly."""
        self.open(Config.LOGIN_URL)
        logger.info("LoginPage loaded.")
        return self

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def enter_email(self, email: str) -> None:
        self.enter_text(*self._EMAIL_INPUT, email)
        logger.debug(f"Email entered: {email!r}")

    def enter_password(self, password: str) -> None:
        self.enter_text(*self._PASSWORD_INPUT, password)
        logger.debug("Password entered.")

    def click_submit(self) -> None:
        logger.info("Submitting login form.")
        self.click(*self._SUBMIT_BTN)

    def login(self, email: str, password: str) -> None:
        """Composite action: fill credentials and submit."""
        self.enter_email(email)
        self.enter_password(password)
        self.click_submit()

    def click_logout(self) -> None:
        """Click the profile icon to reveal the logout option, then click logout."""
        logger.info("Attempting logout.")
        try:
            self.click(*self._PROFILE_ICON)
        except Exception:
            logger.debug("No separate profile icon click needed for logout.")
        self.click(*self._LOGOUT_BTN)

    # ------------------------------------------------------------------
    # State queries
    # ------------------------------------------------------------------

    def is_login_page_loaded(self) -> bool:
        return self.is_url_contains("sign-in") or self.is_url_contains("login")

    def get_error_message(self) -> str:
        """Return the text of the visible error message (if any)."""
        try:
            msg = self.get_text(*self._ERROR_MSG)
            logger.info(f"Error message displayed: {msg!r}")
            return msg
        except Exception:
            return ""

    def is_error_message_visible(self) -> bool:
        visible = self.is_element_visible(*self._ERROR_MSG)
        logger.info(f"Error message visible: {visible}")
        return visible

    def is_logged_in(self) -> bool:
        """
        Heuristic: after login the URL changes away from sign-in and
        a profile icon appears. Check both conditions.
        """
        url_changed = not (
            "sign-in" in self.get_current_url() or
            "login"   in self.get_current_url()
        )
        profile_visible = self.is_element_visible(*self._PROFILE_ICON)
        logged_in = url_changed or profile_visible
        logger.info(f"Logged-in status: {logged_in} "
                    f"(url_changed={url_changed}, profile_visible={profile_visible})")
        return logged_in

    def is_logged_out(self) -> bool:
        """Return True if user has been redirected away from a logged-in state."""
        current_url = self.get_current_url()
        return (
            "sign-in" in current_url or
            "login"   in current_url or
            current_url == Config.BASE_URL or
            current_url == Config.BASE_URL + "/"
        )
