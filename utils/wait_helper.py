"""
utils/wait_helper.py
Thin wrapper around Selenium's WebDriverWait with reusable explicit-wait
methods.  Prefer these over raw time.sleep() calls in page objects.
"""

import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from config.config import Config

logger = logging.getLogger(__name__)


class WaitHelper:
    def __init__(self, driver, timeout: int = Config.EXPLICIT_WAIT):
        self.driver = driver
        self.timeout = timeout
        self._wait = WebDriverWait(driver, timeout)

    # ── Visibility ─────────────────────────────────────────────
    def for_element_visible(self, locator: tuple):
        """Wait until element is present AND visible in viewport."""
        try:
            return self._wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            logger.error(f"Element not visible after {self.timeout}s: {locator}")
            raise

    def for_element_invisible(self, locator: tuple):
        """Wait until element is gone / hidden."""
        return self._wait.until(EC.invisibility_of_element_located(locator))

    # ── Clickability ───────────────────────────────────────────
    def for_element_clickable(self, locator: tuple):
        try:
            return self._wait.until(EC.element_to_be_clickable(locator))
        except TimeoutException:
            logger.error(f"Element not clickable after {self.timeout}s: {locator}")
            raise

    # ── Presence ───────────────────────────────────────────────
    def for_element_present(self, locator: tuple):
        return self._wait.until(EC.presence_of_element_located(locator))

    def for_all_elements_present(self, locator: tuple):
        return self._wait.until(EC.presence_of_all_elements_located(locator))

    # ── Text / URL ─────────────────────────────────────────────
    def for_text_in_element(self, locator: tuple, text: str):
        return self._wait.until(EC.text_to_be_present_in_element(locator, text))

    def for_url_contains(self, partial_url: str):
        return self._wait.until(EC.url_contains(partial_url))

    def for_url_to_be(self, url: str):
        return self._wait.until(EC.url_to_be(url))

    # ── Utility ────────────────────────────────────────────────
    def is_element_present(self, locator: tuple) -> bool:
        """Non-throwing check — returns True/False."""
        try:
            WebDriverWait(self.driver, 3).until(EC.presence_of_element_located(locator))
            return True
        except (TimeoutException, NoSuchElementException):
            return False
