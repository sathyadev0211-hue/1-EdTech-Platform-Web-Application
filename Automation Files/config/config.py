# config/config.py
# ============================================================
# Central configuration for the GUVI test automation suite.
# All environment-specific values are maintained here so that
# only this file needs to change when the target environment
# changes (e.g., staging vs production).
# ============================================================

import os


class Config:
    """Holds global test configuration constants."""

    # --- Application URLs ---
    BASE_URL: str = "https://www.guvi.in"
    LOGIN_URL: str = "https://www.guvi.in/sign-in/"
    REGISTER_URL: str = "https://www.guvi.in/register/"

    # --- Expected UI Text ---
    EXPECTED_TITLE: str = "GUVI | Learn to code in your native language"

    # --- Valid Credentials (override via environment variables in CI) ---
    VALID_EMAIL: str = os.getenv("GUVI_EMAIL", "your_valid_email@example.com")
    VALID_PASSWORD: str = os.getenv("GUVI_PASSWORD", "your_valid_password")

    # --- Browser Settings ---
    BROWSER: str = os.getenv("BROWSER", "chrome")   # chrome | firefox | edge
    HEADLESS: bool = os.getenv("HEADLESS", "true").lower() == "true"
    IMPLICIT_WAIT: int = 10       # seconds
    EXPLICIT_WAIT: int = 15       # seconds
    PAGE_LOAD_TIMEOUT: int = 30   # seconds

    # --- Allure / HTML Report Directories ---
    ALLURE_RESULTS_DIR: str = "reports/allure-results"
    HTML_REPORT_PATH: str = "reports/html/report.html"

    # --- Test Data Excel File ---
    TEST_DATA_FILE: str = "test_data/test_data.xlsx"
