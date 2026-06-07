"""
tests/test_login.py
Test cases covering authentication — valid, invalid, edge-case scenarios.
Target site: https://www.saucedemo.com
"""

import pytest
from config.config import Config


class TestLoginSuccess:
    """Happy-path login tests."""

    def test_valid_login_redirects_to_inventory(self, login_page):
        """Standard user should land on the inventory page."""
        login_page.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
        assert "inventory" in login_page.get_current_url(), (
            "After valid login the URL should contain 'inventory'"
        )

    def test_page_title_after_login(self, login_page):
        login_page.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
        assert "Swag Labs" in login_page.get_title()

    def test_login_page_logo_visible(self, login_page):
        assert login_page.is_logo_visible(), "Swag Labs logo should be visible on login page"


class TestLoginFailure:
    """Negative tests — incorrect or blocked credentials."""

    def test_wrong_password_shows_error(self, login_page):
        login_page.login(Config.VALID_USERNAME, "wrong_password")
        assert login_page.is_error_displayed(), "Error message should appear"
        error = login_page.get_error_message()
        assert "Username and password do not match" in error

    def test_wrong_username_shows_error(self, login_page):
        login_page.login("nonexistent_user", Config.VALID_PASSWORD)
        assert login_page.is_error_displayed()

    def test_empty_username_shows_error(self, login_page):
        login_page.login("", Config.VALID_PASSWORD)
        error = login_page.get_error_message()
        assert "Username is required" in error

    def test_empty_password_shows_error(self, login_page):
        login_page.login(Config.VALID_USERNAME, "")
        error = login_page.get_error_message()
        assert "Password is required" in error

    def test_both_fields_empty_shows_error(self, login_page):
        login_page.login("", "")
        assert login_page.is_error_displayed()

    def test_locked_user_cannot_login(self, login_page):
        login_page.login(Config.LOCKED_USERNAME, Config.VALID_PASSWORD)
        error = login_page.get_error_message()
        assert "locked out" in error.lower()

    def test_error_message_dismissable(self, login_page):
        """The ✕ button on the error banner should hide it."""
        login_page.login("", "")
        assert login_page.is_error_displayed()
        login_page.close_error()
        assert not login_page.is_error_displayed(), "Error should be gone after closing"


class TestLoginNavigation:
    """After logout the user should be back at the login page."""

    def test_logout_returns_to_login(self, inventory_page):
        from pages.inventory_page import InventoryPage

        inv = InventoryPage(inventory_page.driver)

        inv.logout()

        print("\nCURRENT URL =", inv.get_current_url())

        assert "saucedemo.com" in inv.get_current_url()
        assert "inventory" not in inv.get_current_url()