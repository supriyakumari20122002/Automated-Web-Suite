"""
pages/cart_page.py
Page Object for the SauceDemo cart screen.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    # ── Locators ───────────────────────────────────────────────
    _PAGE_TITLE       = (By.CLASS_NAME, "title")
    _CART_ITEMS       = (By.CLASS_NAME, "cart_item")
    _ITEM_NAMES       = (By.CLASS_NAME, "inventory_item_name")
    _ITEM_PRICES      = (By.CLASS_NAME, "inventory_item_price")
    _ITEM_QUANTITIES  = (By.CLASS_NAME, "cart_quantity")
    _CHECKOUT_BTN     = (By.ID, "checkout")
    _CONTINUE_BTN     = (By.ID, "continue-shopping")
    _REMOVE_BTNS      = (By.CSS_SELECTOR, "[data-test^='remove']")

    # ── Getters ────────────────────────────────────────────────
    def get_page_title(self) -> str:
        return self.get_text(self._PAGE_TITLE)

    def get_cart_item_names(self) -> list[str]:
        return [el.text for el in self.find_all(self._ITEM_NAMES)]

    def get_cart_item_count(self) -> int:
        try:
            return len(self.find_all(self._CART_ITEMS))
        except Exception:
            return 0

    def get_item_quantity(self, index: int = 0) -> int:
        elements = self.find_all(self._ITEM_QUANTITIES)
        return int(elements[index].text)

    def is_item_in_cart(self, product_name: str) -> bool:
        return product_name in self.get_cart_item_names()

    # ── Actions ────────────────────────────────────────────────
    def remove_item(self, index: int = 0):
        buttons = self.find_all(self._REMOVE_BTNS)
        buttons[index].click()

    def proceed_to_checkout(self):
        self.click(self._CHECKOUT_BTN)

    def continue_shopping(self):
        self.click(self._CONTINUE_BTN)

    def is_cart_empty(self) -> bool:
        return self.get_cart_item_count() == 0
