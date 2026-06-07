"""
pages/login_page.py
Page Object for the SauceDemo login screen.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import Config


class LoginPage(BasePage):
    # ── Locators ───────────────────────────────────────────────
    _USERNAME_INPUT  = (By.ID, "user-name")
    _PASSWORD_INPUT  = (By.ID, "password")
    _LOGIN_BUTTON    = (By.ID, "login-button")
    _ERROR_MESSAGE   = (By.CSS_SELECTOR, "[data-test='error']")
    _ERROR_CLOSE_BTN = (By.CLASS_NAME, "error-button")
    _LOGO            = (By.CLASS_NAME, "login_logo")

    # ── Actions ────────────────────────────────────────────────
    def open_login_page(self):
        self.open(Config.BASE_URL)
        return self

    def enter_username(self, username: str):
        self.type_text(self._USERNAME_INPUT, username)
        return self

    def enter_password(self, password: str):
        self.type_text(self._PASSWORD_INPUT, password)
        return self

    def click_login(self):
        self.click(self._LOGIN_BUTTON)
        return self

    def login(self, username: str, password: str):
        """One-shot login helper."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def close_error(self):
        self.click(self._ERROR_CLOSE_BTN)

    # ── Getters ────────────────────────────────────────────────
    def get_error_message(self) -> str:
        return self.get_text(self._ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        return self.is_displayed(self._ERROR_MESSAGE)

    def is_logo_visible(self) -> bool:
        return self.is_displayed(self._LOGO)
