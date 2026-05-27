# pages/home_page.py
# ============================================================
# HomePage models the GUVI landing page elements and actions.
# ============================================================

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage
from config.config import Config
from utils.logger import get_logger

logger = get_logger(__name__)


class HomePage(BasePage):
    """
    Page Object for https://www.guvi.in (landing page).
    Locators are defined as class-level constants to make
    maintenance straightforward when selectors change.
    """

    # ------------------------------------------------------------------
    # Locators
    # ------------------------------------------------------------------
    _LOGIN_BTN      = (By.XPATH, "//a[normalize-space()='Login' or normalize-space()='Sign In']")
    _SIGNUP_BTN     = (By.XPATH, "//a[normalize-space()='Sign up' or normalize-space()='Register' or normalize-space()='Sign Up']")
    _NAV_COURSES    = (By.XPATH, "//*[contains(text(),'Courses')]")
    _NAV_LIVE       = (By.XPATH, "//*[contains(text(),'LIVE Classes') or contains(text(),'Live Classes')]")
    _NAV_PRACTICE   = (By.XPATH, "//*[contains(text(),'Practice')]")
    _DOBBY_WIDGET   = (By.XPATH, "//*[contains(@id,'dobby') or contains(@class,'dobby') "
                                  "or contains(@aria-label,'Dobby') or contains(@src,'dobby') "
                                  "or contains(@class,'chatbot') or contains(@class,'chat-widget') "
                                  "or contains(@id,'chat')]")

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def load(self) -> "HomePage":
        """Open the GUVI homepage and return self for chaining."""
        self.open(Config.BASE_URL)
        logger.info("HomePage loaded.")
        return self

    def get_page_title(self) -> str:
        title = self.get_title()
        logger.info(f"Page title: {title!r}")
        return title

    def get_current_page_url(self) -> str:
        return self.get_current_url()

    # --- Login button ---

    def is_login_button_visible(self) -> bool:
        visible = self.is_element_visible(*self._LOGIN_BTN)
        logger.info(f"Login button visible: {visible}")
        return visible

    def click_login_button(self) -> None:
        logger.info("Clicking Login button.")
        self.click(*self._LOGIN_BTN)

    # --- Sign-Up button ---

    def is_signup_button_visible(self) -> bool:
        visible = self.is_element_visible(*self._SIGNUP_BTN)
        logger.info(f"Sign-Up button visible: {visible}")
        return visible

    def click_signup_button(self) -> None:
        logger.info("Clicking Sign-Up button.")
        self.click(*self._SIGNUP_BTN)

    # --- Navigation menu items ---

    def is_courses_menu_visible(self) -> bool:
        return self.is_element_visible(*self._NAV_COURSES)

    def is_live_classes_menu_visible(self) -> bool:
        return self.is_element_visible(*self._NAV_LIVE)

    def is_practice_menu_visible(self) -> bool:
        return self.is_element_visible(*self._NAV_PRACTICE)

    # --- Dobby assistant ---

    def is_dobby_assistant_present(self) -> bool:
        present = self.is_element_present(*self._DOBBY_WIDGET)
        logger.info(f"Dobby assistant present: {present}")
        return present
