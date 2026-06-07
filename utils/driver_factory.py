"""
utils/driver_factory.py

Creates and configures WebDriver instances for Chrome, Firefox, and Edge.
Uses webdriver-manager to auto-download the correct driver binary.
"""

import logging
import tempfile

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from config.config import Config

logger = logging.getLogger(__name__)


class DriverFactory:
    """Factory that returns a fully configured WebDriver instance."""

    @staticmethod
    def get_driver(
        browser: str = None,
        headless: bool = None
    ) -> webdriver.Remote:

        browser = (browser or Config.BROWSER).lower()
        headless = (
            headless
            if headless is not None
            else Config.HEADLESS
        )

        logger.info(
            f"Creating '{browser}' driver (headless={headless})"
        )

        if browser == "chrome":
            return DriverFactory._chrome(headless)

        elif browser == "firefox":
            return DriverFactory._firefox(headless)

        elif browser == "edge":
            return DriverFactory._edge(headless)

        else:
            raise ValueError(
                f"Unsupported browser: '{browser}'. "
                f"Choose chrome | firefox | edge."
            )

    # ──────────────────────────────────────────────
    # Chrome
    # ──────────────────────────────────────────────
    @staticmethod
    def _chrome(headless: bool) -> webdriver.Chrome:

        options = webdriver.ChromeOptions()
        temp_profile = tempfile.mkdtemp()

        options.add_argument(f"--user-data-dir={temp_profile}")
        options.add_argument("--guest")
        options.add_argument("--disable-features=PasswordLeakDetection")
        options.add_argument("--disable-password-generation")

        # Disable Chrome password manager popups
        options.add_experimental_option(
            "prefs",
            {
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
            },
        )

        # Disable annoying browser UI
        options.add_argument("--disable-save-password-bubble")
        options.add_argument("--disable-notifications")

        if headless:
            options.add_argument("--headless=new")

        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")

        options.add_argument(
            f"--window-size="
            f"{Config.WINDOW_SIZE[0]},"
            f"{Config.WINDOW_SIZE[1]}"
        )

        options.add_argument("--log-level=3")

        options.add_experimental_option(
            "excludeSwitches",
            ["enable-logging"]
        )

        driver_path = ChromeDriverManager().install()

        # webdriver-manager occasionally returns
        # THIRD_PARTY_NOTICES.chromedriver
        if "THIRD_PARTY_NOTICES.chromedriver" in driver_path:
            driver_path = driver_path.replace(
                "THIRD_PARTY_NOTICES.chromedriver",
                "chromedriver"
            )

        service = ChromeService(driver_path)

        driver = webdriver.Chrome(
            service=service,
            options=options
        )

        DriverFactory._apply_timeouts(driver)

        return driver

    # ──────────────────────────────────────────────
    # Firefox
    # ──────────────────────────────────────────────
    @staticmethod
    def _firefox(headless: bool) -> webdriver.Firefox:

        options = webdriver.FirefoxOptions()

        if headless:
            options.add_argument("--headless")

        options.add_argument(
            f"--width={Config.WINDOW_SIZE[0]}"
        )

        options.add_argument(
            f"--height={Config.WINDOW_SIZE[1]}"
        )

        service = FirefoxService(
            GeckoDriverManager().install()
        )

        driver = webdriver.Firefox(
            service=service,
            options=options
        )

        DriverFactory._apply_timeouts(driver)

        return driver

    # ──────────────────────────────────────────────
    # Edge
    # ──────────────────────────────────────────────
    @staticmethod
    def _edge(headless: bool) -> webdriver.Edge:

        options = webdriver.EdgeOptions()

        if headless:
            options.add_argument("--headless=new")

        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        options.add_argument(
            f"--window-size="
            f"{Config.WINDOW_SIZE[0]},"
            f"{Config.WINDOW_SIZE[1]}"
        )

        service = EdgeService(
            EdgeChromiumDriverManager().install()
        )

        driver = webdriver.Edge(
            service=service,
            options=options
        )

        DriverFactory._apply_timeouts(driver)

        return driver

    # ──────────────────────────────────────────────
    # Shared
    # ──────────────────────────────────────────────
    @staticmethod
    def _apply_timeouts(driver):

        driver.implicitly_wait(
            Config.IMPLICIT_WAIT
        )

        driver.set_page_load_timeout(
            Config.PAGE_LOAD_TIMEOUT
        )

        driver.maximize_window()