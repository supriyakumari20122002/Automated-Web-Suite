"""
pages/base_page.py
All page objects inherit from BasePage.
Provides common interactions so individual pages stay lean and readable.
"""

import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select

from utils.wait_helper import WaitHelper
from utils.screenshot_helper import ScreenshotHelper

logger = logging.getLogger(__name__)


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitHelper(driver)
        self.actions = ActionChains(driver)

    # ── Navigation ─────────────────────────────────────────────
    def open(self, url: str):
        logger.info(f"Opening: {url}")
        self.driver.get(url)

    def get_current_url(self) -> str:
        return self.driver.current_url

    def get_title(self) -> str:
        return self.driver.title

    def refresh(self):
        self.driver.refresh()

    def go_back(self):
        self.driver.back()

    # ── Element Interaction ────────────────────────────────────
    def find(self, locator: tuple):
        return self.wait.for_element_visible(locator)

    def find_all(self, locator: tuple):
        return self.wait.for_all_elements_present(locator)

    def click(self, locator: tuple):
        element = self.wait.for_element_clickable(locator)
        logger.debug(f"Click: {locator}")
        element.click()

    def type_text(self, locator: tuple, text: str, clear_first: bool = True):
        element = self.wait.for_element_visible(locator)
        if clear_first:
            element.clear()
        logger.debug(f"Type '{text}' into {locator}")
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        return self.wait.for_element_visible(locator).text.strip()

    def get_attribute(self, locator: tuple, attr: str) -> str:
        return self.wait.for_element_visible(locator).get_attribute(attr)

    def is_displayed(self, locator: tuple) -> bool:
        return self.wait.is_element_present(locator)

    # ── Dropdown ───────────────────────────────────────────────
    def select_by_value(self, locator: tuple, value: str):
        element = self.find(locator)
        Select(element).select_by_value(value)

    def select_by_visible_text(self, locator: tuple, text: str):
        element = self.find(locator)
        Select(element).select_by_visible_text(text)

    # ── JavaScript helpers ─────────────────────────────────────
    def scroll_to_element(self, locator: tuple):
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def js_click(self, locator: tuple):
        """Fallback click via JS — useful for elements covered by overlays."""
        element = self.find(locator)
        self.driver.execute_script("arguments[0].click();", element)

    # ── Misc ───────────────────────────────────────────────────
    def take_screenshot(self, name: str) -> str:
        return ScreenshotHelper.capture(self.driver, name)
