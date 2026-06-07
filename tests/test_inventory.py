"""
tests/test_inventory.py
Test cases for the inventory / products page.
Target site: https://www.saucedemo.com
"""

import pytest
from pages.inventory_page import InventoryPage
from config.config import Config, TestData


class TestInventoryDisplay:
    """Verify the products page renders correctly after login."""

    def test_inventory_page_title(self, inventory_page):
        assert inventory_page.get_page_title() == "Products"

    def test_inventory_url_contains_inventory(self, inventory_page):
        assert inventory_page.is_on_inventory_page()

    def test_six_products_displayed(self, inventory_page):
        assert inventory_page.get_product_count() == 6

    def test_all_expected_products_present(self, inventory_page):
        names = inventory_page.get_product_names()
        for expected in TestData.EXPECTED_PRODUCTS:
            assert expected in names, f"Expected product '{expected}' not found"

    def test_product_prices_are_positive(self, inventory_page):
        prices = inventory_page.get_product_prices()
        assert len(prices) == 6
        for price in prices:
            assert price > 0, f"Price should be positive, got {price}"


class TestInventorySorting:
    """Verify the sort dropdown reorders products correctly."""

    def test_sort_a_to_z(self, inventory_page):
        inventory_page.sort_products("az")
        names = inventory_page.get_product_names()
        assert names == sorted(names), "Products should be sorted A→Z"

    def test_sort_z_to_a(self, inventory_page):
        inventory_page.sort_products("za")
        names = inventory_page.get_product_names()
        assert names == sorted(names, reverse=True), "Products should be sorted Z→A"

    def test_sort_price_low_to_high(self, inventory_page):
        inventory_page.sort_products("lohi")
        prices = inventory_page.get_product_prices()
        assert prices == sorted(prices), "Products should be sorted by price low→high"

    def test_sort_price_high_to_low(self, inventory_page):
        inventory_page.sort_products("hilo")
        prices = inventory_page.get_product_prices()
        assert prices == sorted(prices, reverse=True), "Products should be sorted by price high→low"


class TestInventoryCartInteraction:
    """Add / remove items from the inventory page and check the cart badge."""

    def test_add_single_item_updates_cart_badge(self, inventory_page):
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        assert inventory_page.get_cart_count() == 1

    def test_add_two_items_updates_cart_badge(self, inventory_page):
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.add_product_to_cart("Sauce Labs Bike Light")
        assert inventory_page.get_cart_count() == 2

    def test_add_all_items_shows_correct_badge(self, inventory_page):
        inventory_page.add_all_products_to_cart()
        assert inventory_page.get_cart_count() == 6

    def test_remove_item_decrements_badge(self, inventory_page):
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.add_product_to_cart("Sauce Labs Bike Light")
        inventory_page.remove_first_product_from_cart()
        assert inventory_page.get_cart_count() == 1

    def test_cart_badge_absent_when_cart_empty(self, inventory_page):
        # No items added — badge should not exist
        assert inventory_page.get_cart_count() == 0

    def test_navigate_to_cart(self, inventory_page):
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.go_to_cart()
        assert "cart" in inventory_page.get_current_url()
