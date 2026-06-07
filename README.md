# Automated Web Test Suite — SauceDemo

A production-grade Selenium + Pytest automation framework targeting [saucedemo.com](https://www.saucedemo.com).

---

## Project Structure

```
project/
├── config/
│   └── config.py          # Centralised settings & test data
├── pages/
│   ├── base_page.py        # Common Selenium interactions
│   ├── login_page.py       # Login screen POM
│   ├── inventory_page.py   # Products screen POM
│   ├── cart_page.py        # Shopping cart POM
│   └── checkout_page.py    # Checkout steps one/two/complete POM
├── utils/
│   ├── driver_factory.py   # WebDriver factory (Chrome / Firefox / Edge)
│   ├── wait_helper.py      # Explicit-wait wrappers
│   └── screenshot_helper.py# Auto-capture on failure
├── tests/
│   ├── test_login.py       # Authentication tests
│   ├── test_inventory.py   # Product page & sorting tests
│   ├── test_cart.py        # Cart management tests
│   ├── test_checkout.py    # Checkout step-one/two/complete tests
│   └── test_e2e_flows.py   # Full end-to-end purchase flows
├── reports/                # HTML report + screenshots (auto-created)
├── conftest.py             # Shared fixtures & failure hooks
├── pytest.ini              # Pytest configuration
├── Requirements.txt
├── .env.example
└── .gitignore
```

---

## Quick Start

### 1. Clone & create a virtual environment

```bash
git clone <repo-url>
cd project
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r Requirements.txt
```

### 3. Configure environment (optional)

```bash
cp .env.example .env
# Edit .env to override defaults
```

### 4. Run the tests

```bash
# All tests
pytest

# Specific module
pytest tests/test_login.py

# Headless Chrome
HEADLESS=true pytest

# Parallel (4 workers)
pytest -n 4

# With Allure report
pytest --alluredir=allure-results
allure serve allure-results
```

---

## Configuration

| Variable          | Default              | Description                     |
|-------------------|----------------------|---------------------------------|
| `BASE_URL`        | https://www.saucedemo.com | Target site URL             |
| `BROWSER`         | `chrome`             | `chrome` / `firefox` / `edge`   |
| `HEADLESS`        | `false`              | Run without a visible browser   |
| `VALID_USERNAME`  | `standard_user`      | Login credential                |
| `VALID_PASSWORD`  | `secret_sauce`       | Login credential                |

---

## Test Coverage

| Module               | Tests | What's covered                                      |
|----------------------|-------|-----------------------------------------------------|
| `test_login.py`      | 10    | Valid login, error messages, locked user, logout    |
| `test_inventory.py`  | 10    | Product display, sorting (A-Z/Z-A/price), cart badge|
| `test_cart.py`       | 9     | Add/remove items, navigate from cart                |
| `test_checkout.py`   | 13    | Form validation, totals, confirmation screen        |
| `test_e2e_flows.py`  | 6     | Full purchase journeys including edge cases         |

---

## Reports

After each run, an HTML report is generated at `reports/report.html`.  
Screenshots for failed tests are saved to `reports/screenshots/`.

---

## Design Principles

- **Page Object Model** — each screen has its own class; tests stay readable.
- **Explicit waits only** — `WaitHelper` wraps `WebDriverWait`; no `time.sleep()`.
- **Auto-screenshot on failure** — `conftest.py` hook captures a PNG for every failed test.
- **Environment-driven config** — switch browsers or credentials without touching test code.
- **Zero hard-coded credentials** — all secrets come from `.env` or environment variables.
