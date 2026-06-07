"""
tests/test_e2e_flows.py
End-to-end full flow tests — login → browse → cart → checkout → complete.
Target site: https://www.saucedemo.com
"""

import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from config.config import Config, TestData


class TestE2EHappyPath:
    """Complete purchase journeys for a standard user."""

    def test_buy_single_item_end_to_end(self, driver):
        """Login → add one item → checkout → verify confirmation."""
        # Login
        login = LoginPage(driver)
        login.open_login_page()
        login.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)

        # Add item
        inventory = InventoryPage(driver)
        assert inventory.is_on_inventory_page()
        inventory.add_product_to_cart("Sauce Labs Backpack")
        assert inventory.get_cart_count() == 1

        # Cart
        inventory.go_to_cart()
        cart = CartPage(driver)
        assert cart.is_item_in_cart("Sauce Labs Backpack")

        # Checkout step one
        cart.proceed_to_checkout()
        checkout = CheckoutPage(driver)
        info = TestData.CHECKOUT_INFO
        checkout.fill_checkout_info(
            info["first_name"], info["last_name"], info["postal_code"]
        )
        checkout.click_continue()

        # Checkout step two
        assert "checkout-step-two" in checkout.get_current_url()
        item_total = checkout.get_item_total()
        tax = checkout.get_tax()
        total = checkout.get_total()
        assert abs(total - (item_total + tax)) < 0.01

        # Complete
        checkout.finish_order()
        assert "Thank you" in checkout.get_complete_header()

    def test_buy_all_items_end_to_end(self, driver):
        """Login → add all 6 items → checkout → confirm."""
        login = LoginPage(driver)
        login.open_login_page()
        login.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)

        inventory = InventoryPage(driver)
        inventory.add_all_products_to_cart()
        assert inventory.get_cart_count() == 6

        inventory.go_to_cart()
        cart = CartPage(driver)
        assert cart.get_cart_item_count() == 6

        cart.proceed_to_checkout()
        checkout = CheckoutPage(driver)
        info = TestData.CHECKOUT_INFO
        checkout.fill_checkout_info(
            info["first_name"], info["last_name"], info["postal_code"]
        )
        checkout.click_continue()

        assert checkout.get_item_total() > 0
        checkout.finish_order()
        assert "Thank you" in checkout.get_complete_header()

        checkout.go_back_home()
        assert "inventory" in checkout.get_current_url()

    def test_sort_then_buy_cheapest_item(self, driver):
        """Sort low→high, add the cheapest item, complete checkout."""
        login = LoginPage(driver)
        login.open_login_page()
        login.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)

        inventory = InventoryPage(driver)
        inventory.sort_products("lohi")
        prices_before = inventory.get_product_prices()
        assert prices_before == sorted(prices_before)

        cheapest_name = inventory.get_product_names()[0]
        inventory.add_product_to_cart(cheapest_name)
        inventory.go_to_cart()

        cart = CartPage(driver)
        assert cart.is_item_in_cart(cheapest_name)

        cart.proceed_to_checkout()
        checkout = CheckoutPage(driver)
        info = TestData.CHECKOUT_INFO
        checkout.fill_checkout_info(
            info["first_name"], info["last_name"], info["postal_code"]
        )
        checkout.click_continue()
        checkout.finish_order()
        assert "Thank you" in checkout.get_complete_header()


class TestE2EEdgeCases:
    """Edge-case flows."""

    def test_remove_item_in_cart_then_checkout(self, driver):
        """Add two items, remove one in the cart, then complete checkout."""
        login = LoginPage(driver)
        login.open_login_page()
        login.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)

        inventory = InventoryPage(driver)
        inventory.add_product_to_cart("Sauce Labs Backpack")
        inventory.add_product_to_cart("Sauce Labs Bike Light")
        inventory.go_to_cart()

        cart = CartPage(driver)
        assert cart.get_cart_item_count() == 2
        cart.remove_item(0)
        assert cart.get_cart_item_count() == 1

        cart.proceed_to_checkout()
        checkout = CheckoutPage(driver)
        info = TestData.CHECKOUT_INFO
        checkout.fill_checkout_info(
            info["first_name"], info["last_name"], info["postal_code"]
        )
        checkout.click_continue()
        checkout.finish_order()
        assert "Thank you" in checkout.get_complete_header()

    def test_continue_shopping_from_cart_then_buy(self, driver):
        """Navigate back from cart, add another item, then complete purchase."""
        login = LoginPage(driver)
        login.open_login_page()
        login.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)

        inventory = InventoryPage(driver)
        inventory.add_product_to_cart("Sauce Labs Backpack")
        inventory.go_to_cart()

        cart = CartPage(driver)
        cart.continue_shopping()                       # back to inventory
        assert "inventory" in inventory.get_current_url()

        inventory.add_product_to_cart("Sauce Labs Onesie")
        assert inventory.get_cart_count() == 2

        inventory.go_to_cart()
        cart2 = CartPage(driver)
        cart2.proceed_to_checkout()
        checkout = CheckoutPage(driver)
        info = TestData.CHECKOUT_INFO
        checkout.fill_checkout_info(
            info["first_name"], info["last_name"], info["postal_code"]
        )
        checkout.click_continue()
        checkout.finish_order()
        assert "Thank you" in checkout.get_complete_header()

    def test_logout_and_login_again(self, driver):
        """Logout then log back in — session should be clean."""
        login = LoginPage(driver)
        login.open_login_page()
        login.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)

        inventory = InventoryPage(driver)
        inventory.add_product_to_cart("Sauce Labs Backpack")
        inventory.logout()

        assert "inventory" not in inventory.get_current_url()

        # Log in again — cart should be empty
        login2 = LoginPage(driver)
        login2.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
        inventory2 = InventoryPage(driver)
        assert inventory2.get_cart_count() == 1
