# GUVI Web Automation Test Suite

> Automated UI test suite for **https://www.guvi.in** built with  
> **Python · Selenium 4 · Pytest · Allure Reports · OpenPyXL (Excel-driven data)**

---

## Table of Contents

1. [Project Overview](#1-project-overview)  
2. [Architecture & Folder Structure](#2-architecture--folder-structure)  
3. [Test Cases Covered](#3-test-cases-covered)  
4. [Tech Stack](#4-tech-stack)  
5. [Prerequisites](#5-prerequisites)  
6. [Installation](#6-installation)  
7. [Configuration](#7-configuration)  
8. [Running the Tests](#8-running-the-tests)  
9. [Test Reports](#9-test-reports)  
10. [Excel Test Data](#10-excel-test-data)  
11. [Design Patterns & Coding Practices](#11-design-patterns--coding-practices)  
12. [CI/CD Integration](#12-cicd-integration)  
13. [Contributing](#13-contributing)  

---

## 1. Project Overview

This project automates functional UI testing of the GUVI EdTech platform. It validates:

- Page load and URL integrity  
- Page title accuracy  
- Visibility and clickability of key UI elements (Login, Sign-Up, nav menu)  
- Navigation and redirect correctness  
- Login with **valid** credentials (positive) and **10 invalid scenarios** (negative)  
- Presence of the Dobby chatbot assistant  
- Logout functionality and post-logout session invalidation  

---

## 2. Architecture & Folder Structure

```
guvi_automation/
│
├── config/
│   ├── __init__.py
│   └── config.py               # All environment settings (URLs, timeouts, paths)
│
├── pages/                      # Page Object Model (POM) layer
│   ├── __init__.py
│   ├── base_page.py            # Shared Selenium helpers (find, click, wait …)
│   ├── home_page.py            # GUVI homepage elements & actions
│   └── login_page.py          # Sign-in / sign-out page elements & actions
│
├── tests/                      # Test modules (one file per TC group)
│   ├── __init__.py
│   ├── test_tc01_tc02_url_and_title.py
│   ├── test_tc03_tc05_buttons_and_nav.py
│   ├── test_tc06_tc07_login.py          # Excel-driven login tests
│   ├── test_tc08_tc09_ui_elements.py
│   └── test_tc10_logout.py
│
├── utils/
│   ├── __init__.py
│   ├── driver_factory.py       # WebDriver creation (Chrome / Firefox / Edge)
│   ├── excel_reader.py         # openpyxl wrapper for test data sheets
│   └── logger.py              # Centralised logging (console + rotating file)
│
├── test_data/
│   └── test_data.xlsx          # LoginData | NavigationData | UIElementData
│
├── reports/                    # Auto-generated at runtime (git-ignored)
│   ├── allure-results/
│   ├── html/
│   ├── screenshots/
│   └── logs/
│
├── drivers/                    # Optional: place chromedriver/geckodriver here
│
├── conftest.py                 # ALL pytest fixtures live here (per review)
├── pytest.ini                  # Pytest settings, markers, Allure dir
├── requirements.txt
├── .gitignore
└── README.md
```

### Why this structure?

| Layer | Responsibility |
|-------|---------------|
| `config/` | Single source of truth for all URLs, timeouts, and credentials |
| `pages/` | Hides raw Selenium from tests (Page Object Model) |
| `tests/` | Pure assertion logic – no driver or locator details |
| `utils/` | Reusable helpers (driver creation, data reading, logging) |
| `conftest.py` | Fixtures shared across **all** test files in one place |
| `test_data/` | Data managed by non-engineers in Excel without code changes |

---

## 3. Test Cases Covered

| TC ID | Scenario | Type |
|-------|----------|------|
| TC-01 | Valid URL loads successfully | Positive |
| TC-01N | Invalid URL / non-existent path | **Negative** |
| TC-02 | Page title matches expected value | Positive |
| TC-02N | Login page title differs from homepage | **Negative** |
| TC-03 | Login button visible & clickable | Positive |
| TC-03N | No redirect loop from login page | **Negative** |
| TC-04 | Sign-Up button visible & redirects | Positive |
| TC-04N | Direct register URL accessible | **Negative** |
| TC-05 | Sign-Up redirect URL exact match (Excel-driven) | Positive |
| TC-05N | Register page has different title | **Negative** |
| TC-06 | Login with valid credentials (Excel-driven) | Positive |
| TC-07a | Login – wrong password | **Negative** |
| TC-07b | Login – wrong email | **Negative** |
| TC-07c | Login – empty email | **Negative** |
| TC-07d | Login – empty password | **Negative** |
| TC-07e | Login – both fields empty | **Negative** |
| TC-07f | Login – invalid email format | **Negative** |
| TC-07g | Login – SQL injection attempt | **Negative** |
| TC-07h | Login – XSS payload | **Negative** |
| TC-07i | Login – whitespace-only email | **Negative** |
| TC-07j | Login – very long email (256+ chars) | **Negative** |
| TC-08 | Courses / LIVE Classes / Practice menu visible | Positive |
| TC-08N | Menu context after navigation | **Negative** |
| TC-09 | Dobby assistant present on homepage | Positive |
| TC-09N | Dobby on login page context check | **Negative** |
| TC-10 | Logout after valid login | Positive |
| TC-10N | Access protected page after logout | **Negative** |
| TC-10N2 | Logout button absent for anonymous user | **Negative** |

---

## 4. Tech Stack

| Tool | Version | Purpose |
|------|---------|---------|
| Python | 3.10+ | Language |
| Selenium | 4.20+ | Browser automation |
| Pytest | 8.2+ | Test runner & fixtures |
| allure-pytest | 2.13+ | Rich HTML/JSON test reports |
| pytest-html | 4.1+ | Lightweight standalone HTML report |
| openpyxl | 3.1+ | Read/write Excel test data |
| webdriver-manager | 4.0+ | Auto-download browser drivers |

---

## 5. Prerequisites

- Python 3.10 or higher  
- Google Chrome / Firefox / Edge installed  
- Allure CLI (for rendering Allure reports):  
  ```bash
  # macOS
  brew install allure
  # Windows (Scoop)
  scoop install allure
  # Linux
  sudo apt-get install allure
  ```

---

## 6. Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/guvi-automation.git
cd guvi-automation

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## 7. Configuration

### Environment Variables (recommended for credentials)

```bash
export GUVI_EMAIL="your_email@example.com"
export GUVI_PASSWORD="your_password"
export BROWSER="chrome"          # chrome | firefox | edge
export HEADLESS="true"           # true | false
```

### Or edit `config/config.py` directly

```python
VALID_EMAIL    = "your_email@example.com"
VALID_PASSWORD = "your_password"
BROWSER        = "chrome"
HEADLESS       = True
```

### Update Excel test data

Open `test_data/test_data.xlsx` → **LoginData** sheet → update `TC_LOGIN_01` row  
with real email and password. Other negative rows can stay as-is.

---

## 8. Running the Tests

```bash
# Run the full suite
pytest

# Run a specific test file
pytest tests/test_tc06_tc07_login.py

# Run only negative tests
pytest -m negative

# Run with a visible browser (headless=false)
HEADLESS=false pytest

# Run on Firefox
BROWSER=firefox pytest

# Run with verbose output and stop on first failure
pytest -v -x
```

---

## 9. Test Reports

### Allure Report (recommended)

```bash
# After running tests:
allure serve reports/allure-results
```

This opens a rich interactive report in your browser with:
- Test timeline
- Pass/fail/skip breakdown  
- Per-step details
- Failure screenshots attached automatically

### Standalone HTML Report

```bash
# Generated automatically at:
open reports/html/report.html
```

### Log Files

```
reports/logs/test_run_YYYYMMDD_HHMMSS.log
```

---

## 10. Excel Test Data

`test_data/test_data.xlsx` contains three sheets:

| Sheet | Columns | Used by |
|-------|---------|---------|
| **LoginData** | test_id, scenario, email, password, expected_result, expected_error_msg | TC-06, TC-07 |
| **NavigationData** | test_id, scenario, url, expected_url_fragment, expected_title_fragment, expected_result | TC-05 |
| **UIElementData** | test_id, element_name, expected_visible, expected_clickable, expected_result | TC-08, TC-09 |

To add a new login test case: simply add a new row to the **LoginData** sheet — no code changes needed.

---

## 11. Design Patterns & Coding Practices

- **Page Object Model (POM)** – locators and actions in `pages/`, assertions in `tests/`  
- **Factory Pattern** – `DriverFactory` creates the correct browser instance  
- **Data-Driven Testing** – `ExcelReader` decouples test data from test logic  
- **Centralised Fixtures** – `conftest.py` (root level) holds all fixtures  
- **Allure decorators** – `@allure.story`, `@allure.step`, `@allure.severity` on every test  
- **Screenshot on failure** – `pytest_runtest_makereport` hook in `conftest.py`  
- **Exception handling** – `BasePage` wraps every Selenium call with try/except + logging  
- **OOP** – Every page inherits from `BasePage`; no repeated driver code  
- **Type hints** – All method signatures include return types  
- **Docstrings** – Every class and public method is documented  

---

## 12. CI/CD Integration

Add `.github/workflows/test.yml`:

```yaml
name: GUVI Automation

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        env:
          GUVI_EMAIL:    ${{ secrets.GUVI_EMAIL }}
          GUVI_PASSWORD: ${{ secrets.GUVI_PASSWORD }}
          HEADLESS:      "true"
        run: pytest
      - name: Upload Allure results
        uses: actions/upload-artifact@v4
        with:
          name: allure-results
          path: reports/allure-results/
```

---

## 13. Contributing

1. Fork the repository  
2. Create a feature branch: `git checkout -b feature/tc-new-scenario`  
3. Add your test in the appropriate `tests/test_tc*.py` file  
4. Add corresponding Excel rows in `test_data/test_data.xlsx`  
5. Run `pytest` to confirm all tests pass  
6. Open a Pull Request  

---

*Maintained by the QA Automation team. Questions? Open an issue.*
