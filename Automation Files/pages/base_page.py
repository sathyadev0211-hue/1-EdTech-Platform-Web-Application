# pages/base_page.py
# ============================================================
# BasePage encapsulates all low-level Selenium interactions.
# Every page object inherits from here so driver boilerplate
# is written once and DRY throughout the suite.
# ============================================================

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    ElementNotInteractableException,
)

from config.config import Config
from utils.logger import get_logger

logger = get_logger(__name__)


class BasePage:
    """
    Abstract base for all page objects.
    Provides reusable wrappers around common Selenium operations.
    """

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def open(self, url: str) -> None:
        """Navigate the browser to *url*."""
        logger.info(f"Navigating to: {url}")
        self.driver.get(url)

    def get_current_url(self) -> str:
        return self.driver.current_url

    def get_title(self) -> str:
        return self.driver.title

    # ------------------------------------------------------------------
    # Element finders with explicit waits
    # ------------------------------------------------------------------

    def find_element(self, by: By, locator: str) -> WebElement:
        """Wait until element is present in the DOM, then return it."""
        try:
            return self.wait.until(
                EC.presence_of_element_located((by, locator))
            )
        except TimeoutException:
            logger.error(f"Element not found – locator: ({by}, {locator})")
            raise

    def find_visible_element(self, by: By, locator: str) -> WebElement:
        """Wait until element is visible, then return it."""
        try:
            return self.wait.until(
                EC.visibility_of_element_located((by, locator))
            )
        except TimeoutException:
            logger.error(f"Element not visible – locator: ({by}, {locator})")
            raise

    def find_clickable_element(self, by: By, locator: str) -> WebElement:
        """Wait until element is clickable, then return it."""
        try:
            return self.wait.until(
                EC.element_to_be_clickable((by, locator))
            )
        except TimeoutException:
            logger.error(f"Element not clickable – locator: ({by}, {locator})")
            raise

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def click(self, by: By, locator: str) -> None:
        """Click an element identified by *by* and *locator*."""
        element = self.find_clickable_element(by, locator)
        logger.debug(f"Clicking element: ({by}, {locator})")
        element.click()

    def enter_text(self, by: By, locator: str, text: str) -> None:
        """Clear and type *text* into an input field."""
        element = self.find_visible_element(by, locator)
        element.clear()
        logger.debug(f"Entering text into ({by}, {locator}): {text!r}")
        element.send_keys(text)

    def get_text(self, by: By, locator: str) -> str:
        """Return the visible text of an element."""
        return self.find_visible_element(by, locator).text

    # ------------------------------------------------------------------
    # State queries
    # ------------------------------------------------------------------

    def is_element_visible(self, by: By, locator: str) -> bool:
        """Return True if element is visible within the explicit wait timeout."""
        try:
            self.find_visible_element(by, locator)
            return True
        except (TimeoutException, NoSuchElementException):
            return False

    def is_element_present(self, by: By, locator: str) -> bool:
        """Return True if element is present in the DOM (not necessarily visible)."""
        try:
            self.find_element(by, locator)
            return True
        except (TimeoutException, NoSuchElementException):
            return False

    def is_url_contains(self, fragment: str) -> bool:
        """Return True once the current URL contains *fragment*."""
        try:
            return self.wait.until(EC.url_contains(fragment))
        except TimeoutException:
            return False

    def take_screenshot(self, name: str) -> None:
        """Save a PNG screenshot to reports/screenshots/<name>.png."""
        import os
        screenshot_dir = os.path.join("reports", "screenshots")
        os.makedirs(screenshot_dir, exist_ok=True)
        path = os.path.join(screenshot_dir, f"{name}.png")
        self.driver.save_screenshot(path)
        logger.info(f"Screenshot saved: {path}")
