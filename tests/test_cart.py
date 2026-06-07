"""
tests/test_cart.py
Test cases for the shopping cart screen.
Target site: https://www.saucedemo.com
"""

import pytest
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from config.config import Config


# ── Helper ─────────────────────────────────────────────────────────────────────
def _add_and_go_to_cart(inventory_page: InventoryPage, *product_names) -> CartPage:
    """Add named products then navigate to the cart; return a CartPage."""
    for name in product_names:
        inventory_page.add_product_to_cart(name)
    inventory_page.go_to_cart()
    return CartPage(inventory_page.driver)


# ── Tests ──────────────────────────────────────────────────────────────────────
class TestCartDisplay:
    """Verify cart page renders the correct items."""

    def test_cart_page_title(self, inventory_page):
        inventory_page.go_to_cart()
        cart = CartPage(inventory_page.driver)
        assert cart.get_page_title() == "Your Cart"

    def test_added_item_appears_in_cart(self, inventory_page):
        product = "Sauce Labs Backpack"
        cart = _add_and_go_to_cart(inventory_page, product)
        assert cart.is_item_in_cart(product), f"'{product}' should be in cart"

    def test_multiple_items_appear_in_cart(self, inventory_page):
        products = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
        cart = _add_and_go_to_cart(inventory_page, *products)
        assert cart.get_cart_item_count() == 2

    def test_item_quantity_is_one_by_default(self, inventory_page):
        cart = _add_and_go_to_cart(inventory_page, "Sauce Labs Backpack")
        assert cart.get_item_quantity(0) == 1

    def test_empty_cart_shows_no_items(self, inventory_page):
        inventory_page.go_to_cart()
        cart = CartPage(inventory_page.driver)
        assert cart.is_cart_empty()


class TestCartActions:
    """Remove items and navigate from the cart."""

    def test_remove_item_from_cart(self, inventory_page):
        cart = _add_and_go_to_cart(inventory_page, "Sauce Labs Backpack")
        cart.remove_item(0)
        assert cart.is_cart_empty(), "Cart should be empty after removing the only item"

    def test_remove_one_of_two_items(self, inventory_page):
        cart = _add_and_go_to_cart(
            inventory_page, "Sauce Labs Backpack", "Sauce Labs Bike Light"
        )
        cart.remove_item(0)
        assert cart.get_cart_item_count() == 1

    def test_continue_shopping_returns_to_inventory(self, inventory_page):
        inventory_page.go_to_cart()
        cart = CartPage(inventory_page.driver)
        cart.continue_shopping()
        assert "inventory" in cart.get_current_url()

    def test_checkout_button_navigates_to_checkout(self, inventory_page):
        cart = _add_and_go_to_cart(inventory_page, "Sauce Labs Backpack")
        cart.proceed_to_checkout()
        assert "checkout-step-one" in cart.get_current_url()
