# utils/driver_factory.py
# ============================================================
# DriverFactory centralises browser initialisation logic.
# Adding support for a new browser only requires extending
# the _create_* methods below – no test code changes needed.
# ============================================================

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from config.config import Config


class DriverFactory:
    """
    Factory class responsible for creating and returning a configured
    WebDriver instance based on the browser name in Config.
    """

    @staticmethod
    def get_driver() -> webdriver.Remote:
        """
        Create and return a WebDriver instance.

        Returns:
            webdriver.Remote: Configured Selenium WebDriver.

        Raises:
            ValueError: If an unsupported browser name is supplied.
        """
        browser = Config.BROWSER.lower()

        if browser == "chrome":
            driver = DriverFactory._create_chrome_driver()
        elif browser == "firefox":
            driver = DriverFactory._create_firefox_driver()
        elif browser == "edge":
            driver = DriverFactory._create_edge_driver()
        else:
            raise ValueError(
                f"Unsupported browser '{browser}'. "
                "Supported options: chrome, firefox, edge."
            )

        driver.implicitly_wait(Config.IMPLICIT_WAIT)
        driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        driver.maximize_window()
        return driver

    # ------------------------------------------------------------------
    # Private helpers – one per browser
    # ------------------------------------------------------------------

    @staticmethod
    def _create_chrome_driver() -> webdriver.Chrome:
        options = ChromeOptions()
        if Config.HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")
        service = ChromeService(ChromeDriverManager().install())
        return webdriver.Chrome(service=service, options=options)

    @staticmethod
    def _create_firefox_driver() -> webdriver.Firefox:
        options = FirefoxOptions()
        if Config.HEADLESS:
            options.add_argument("--headless")
        service = FirefoxService(GeckoDriverManager().install())
        return webdriver.Firefox(service=service, options=options)

    @staticmethod
    def _create_edge_driver() -> webdriver.Edge:
        options = EdgeOptions()
        if Config.HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        service = EdgeService(EdgeChromiumDriverManager().install())
        return webdriver.Edge(service=service, options=options)
