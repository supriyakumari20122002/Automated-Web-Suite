"""
tests/test_checkout.py
End-to-end checkout flow tests.
Target site: https://www.saucedemo.com
"""

import pytest
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from config.config import Config, TestData


# ── Helpers ────────────────────────────────────────────────────────────────────
def _reach_checkout_step_one(inventory_page: InventoryPage) -> CheckoutPage:
    """Add one item → cart → checkout step one. Returns CheckoutPage."""
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.go_to_cart()
    cart = CartPage(inventory_page.driver)
    cart.proceed_to_checkout()
    return CheckoutPage(inventory_page.driver)


def _reach_checkout_step_two(inventory_page: InventoryPage) -> CheckoutPage:
    """Complete step one form and advance to the order summary."""
    checkout = _reach_checkout_step_one(inventory_page)
    info = TestData.CHECKOUT_INFO
    checkout.fill_checkout_info(
        info["first_name"], info["last_name"], info["postal_code"]
    )
    checkout.click_continue()
    return checkout


# ── Step One ───────────────────────────────────────────────────────────────────
class TestCheckoutStepOne:
    """Validate the customer info form (step one)."""

    def test_step_one_url(self, inventory_page):
        _reach_checkout_step_one(inventory_page)
        assert "checkout-step-one" in inventory_page.get_current_url()

    def test_valid_info_advances_to_step_two(self, inventory_page):
        checkout = _reach_checkout_step_one(inventory_page)
        info = TestData.CHECKOUT_INFO
        checkout.fill_checkout_info(
            info["first_name"], info["last_name"], info["postal_code"]
        )
        checkout.click_continue()
        assert "checkout-step-two" in checkout.get_current_url()

    def test_missing_first_name_shows_error(self, inventory_page):
        checkout = _reach_checkout_step_one(inventory_page)
        checkout.fill_checkout_info("", "Doe", "10001")
        checkout.click_continue()
        assert checkout.is_error_displayed()
        assert "First Name is required" in checkout.get_error_message()

    def test_missing_last_name_shows_error(self, inventory_page):
        checkout = _reach_checkout_step_one(inventory_page)
        checkout.fill_checkout_info("John", "", "10001")
        checkout.click_continue()
        assert checkout.is_error_displayed()
        assert "Last Name is required" in checkout.get_error_message()

    def test_missing_postal_code_shows_error(self, inventory_page):
        checkout = _reach_checkout_step_one(inventory_page)
        checkout.fill_checkout_info("John", "Doe", "")
        checkout.click_continue()
        assert checkout.is_error_displayed()
        assert "Postal Code is required" in checkout.get_error_message()

    def test_cancel_returns_to_cart(self, inventory_page):
        checkout = _reach_checkout_step_one(inventory_page)
        checkout.click_cancel()
        assert "cart" in checkout.get_current_url()


# ── Step Two ───────────────────────────────────────────────────────────────────
class TestCheckoutStepTwo:
    """Validate the order summary (step two)."""

    def test_step_two_url(self, inventory_page):
        _reach_checkout_step_two(inventory_page)
        assert "checkout-step-two" in inventory_page.get_current_url()

    def test_summary_contains_ordered_item(self, inventory_page):
        checkout = _reach_checkout_step_two(inventory_page)
        assert "Sauce Labs Backpack" in checkout.get_summary_item_names()

    def test_total_equals_item_total_plus_tax(self, inventory_page):
        checkout = _reach_checkout_step_two(inventory_page)
        item_total = checkout.get_item_total()
        tax = checkout.get_tax()
        total = checkout.get_total()
        assert abs(total - (item_total + tax)) < 0.01, (
            f"Total {total} should equal item_total {item_total} + tax {tax}"
        )

    def test_finish_button_completes_order(self, inventory_page):
        checkout = _reach_checkout_step_two(inventory_page)
        checkout.finish_order()
        assert "checkout-complete" in checkout.get_current_url()


# ── Complete page ──────────────────────────────────────────────────────────────
class TestCheckoutComplete:
    """Validate the order confirmation screen."""

    def _reach_complete(self, inventory_page: InventoryPage) -> CheckoutPage:
        checkout = _reach_checkout_step_two(inventory_page)
        checkout.finish_order()
        return checkout

    def test_complete_header_text(self, inventory_page):
        checkout = self._reach_complete(inventory_page)
        assert "Thank you" in checkout.get_complete_header()

    def test_complete_sub_text(self, inventory_page):
        checkout = self._reach_complete(inventory_page)
        text = checkout.get_complete_text()
        assert text != "", "Confirmation sub-text should not be empty"

    def test_back_home_returns_to_inventory(self, inventory_page):
        checkout = self._reach_complete(inventory_page)
        checkout.go_back_home()
        assert "inventory" in checkout.get_current_url()


# ── Full E2E flow ──────────────────────────────────────────────────────────────
class TestFullCheckoutFlow:
    """Single test that walks through the complete happy-path purchase."""

    def test_full_purchase_flow(self, inventory_page):
        # 1. Add two products
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.add_product_to_cart("Sauce Labs Bike Light")

        assert inventory_page.get_cart_count() == 2

        # 2. Go to cart and verify
        inventory_page.go_to_cart()

        cart = CartPage(inventory_page.driver)

        assert cart.get_cart_item_count() == 2

        # 3. Proceed to checkout step one
        cart.proceed_to_checkout()

        checkout = CheckoutPage(inventory_page.driver)

        info = TestData.CHECKOUT_INFO

        checkout.fill_checkout_info(
            info["first_name"],
            info["last_name"],
            info["postal_code"]
        )

        checkout.click_continue()

        # DEBUG
        print("\nURL =", checkout.get_current_url())

        try:
            print("ERROR =", checkout.get_error_message())
        except Exception:
            print("ERROR = None")

        # 4. Verify step two totals
        assert "checkout-step-two" in checkout.get_current_url()

        item_total = checkout.get_item_total()
        tax = checkout.get_tax()
        total = checkout.get_total()

        assert abs(total - (item_total + tax)) < 0.01

        # 5. Finish and confirm
        checkout.finish_order()
        print("AFTER FINISH URL =", checkout.get_current_url()) 

        assert "Thank you" in checkout.get_complete_header()

        # 6. Return home
        checkout.go_back_home()

        assert "inventory" in checkout.get_current_url()