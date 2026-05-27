# conftest.py  (project root)
# ============================================================
# Central pytest fixture file.
# Keeping ALL fixtures here (per review feedback) means any
# test module can use them without any extra imports.
#
# Fixtures defined:
#   driver          – session-scoped WebDriver (one browser lifetime)
#   home_page       – HomePage instance (function-scoped)
#   login_page      – LoginPage instance (function-scoped)
#   excel_reader    – ExcelReader pointed at test_data.xlsx
#   login_data      – parametrised rows from LoginData sheet
#   nav_data        – parametrised rows from NavigationData sheet
#   ui_element_data – parametrised rows from UIElementData sheet
# ============================================================

import os
import pytest
import allure

from utils.driver_factory import DriverFactory
from utils.excel_reader import ExcelReader
from utils.logger import get_logger
from pages.home_page import HomePage
from pages.login_page import LoginPage
from config.config import Config

logger = get_logger("conftest")

# ──────────────────────────────────────────────────────────────
# Allure / HTML report directories
# ──────────────────────────────────────────────────────────────
os.makedirs(Config.ALLURE_RESULTS_DIR, exist_ok=True)
os.makedirs(os.path.dirname(Config.HTML_REPORT_PATH), exist_ok=True)
os.makedirs("reports/screenshots", exist_ok=True)


# ──────────────────────────────────────────────────────────────
# WebDriver fixture  (function scope so each test gets a fresh
#                    browser state; change to "session" for speed)
# ──────────────────────────────────────────────────────────────
@pytest.fixture(scope="function")
def driver():
    """
    Initialise and yield a Selenium WebDriver.
    Captures a screenshot on failure, then quits the browser.
    """
    logger.info("=== Setting up WebDriver ===")
    web_driver = DriverFactory.get_driver()
    yield web_driver

    logger.info("=== Tearing down WebDriver ===")
    web_driver.quit()


# ──────────────────────────────────────────────────────────────
# Page Object fixtures
# ──────────────────────────────────────────────────────────────
@pytest.fixture(scope="function")
def home_page(driver) -> HomePage:
    """Return a HomePage instance bound to the current driver."""
    return HomePage(driver)


@pytest.fixture(scope="function")
def login_page(driver) -> LoginPage:
    """Return a LoginPage instance bound to the current driver."""
    return LoginPage(driver)


# ──────────────────────────────────────────────────────────────
# Excel data fixtures
# ──────────────────────────────────────────────────────────────
@pytest.fixture(scope="session")
def excel_reader() -> ExcelReader:
    """Return an ExcelReader pointed at the shared test-data workbook."""
    return ExcelReader(Config.TEST_DATA_FILE)


@pytest.fixture(scope="session")
def login_data(excel_reader) -> list:
    """All rows from the LoginData sheet as a list of dicts."""
    return excel_reader.get_sheet_data("LoginData")


@pytest.fixture(scope="session")
def nav_data(excel_reader) -> list:
    """All rows from the NavigationData sheet as a list of dicts."""
    return excel_reader.get_sheet_data("NavigationData")


@pytest.fixture(scope="session")
def ui_element_data(excel_reader) -> list:
    """All rows from the UIElementData sheet as a list of dicts."""
    return excel_reader.get_sheet_data("UIElementData")


# ──────────────────────────────────────────────────────────────
# Screenshot-on-failure hook
# ──────────────────────────────────────────────────────────────
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to the Allure report whenever a test fails."""
    outcome = yield
    report  = outcome.get_result()

    if report.when == "call" and report.failed:
        web_driver = item.funcargs.get("driver")
        if web_driver:
            screenshot_dir = "reports/screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)
            # Sanitise test name for use as filename
            safe_name = item.nodeid.replace("/", "_").replace("::", "_")
            path = os.path.join(screenshot_dir, f"FAIL_{safe_name}.png")
            web_driver.save_screenshot(path)
            logger.warning(f"Screenshot on failure saved: {path}")

            # Attach screenshot to Allure report
            with open(path, "rb") as f:
                allure.attach(
                    f.read(),
                    name="failure_screenshot",
                    attachment_type=allure.attachment_type.PNG,
                )
