"""
conftest.py
Pytest fixtures shared across all test modules.
Provides driver setup/teardown and pre-authenticated page objects.
"""

import logging
import pytest

from utils.driver_factory import DriverFactory
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.config import Config

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)


# ── Driver fixture ─────────────────────────────────────────────────────────────
@pytest.fixture(scope="function")
def driver():
    """Yield a fresh WebDriver instance; quit after each test."""
    _driver = DriverFactory.get_driver()
    yield _driver
    _driver.quit()


# ── Page-object fixtures ───────────────────────────────────────────────────────
@pytest.fixture(scope="function")
def login_page(driver):
    """Open the SauceDemo login page and return a LoginPage instance."""
    page = LoginPage(driver)
    page.open_login_page()
    return page


@pytest.fixture(scope="function")
def inventory_page(driver):
    """Log in as the standard user and return an InventoryPage instance."""
    login = LoginPage(driver)
    login.open_login_page()
    login.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
    return InventoryPage(driver)


# ── Failure screenshot hook ────────────────────────────────────────────────────
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver_fixture = item.funcargs.get("driver")
        if driver_fixture:
            test_name = item.nodeid.replace("/", "_").replace("::", "_")
            from utils.screenshot_helper import ScreenshotHelper
            ScreenshotHelper.capture(driver_fixture, test_name)
