"""
pages/inventory_page.py
Page Object for the SauceDemo products (inventory) screen.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class InventoryPage(BasePage):
    # ── Locators ───────────────────────────────────────────────
    _PAGE_TITLE = (By.CLASS_NAME, "title")
    _PRODUCT_ITEMS = (By.CLASS_NAME, "inventory_item")
    _PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    _SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    _BURGER_MENU = (By.ID, "react-burger-menu-btn")
    _LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    _ADD_TO_CART_BTNS = (By.CSS_SELECTOR, "[data-test^='add-to-cart']")
    _REMOVE_BTNS = (By.CSS_SELECTOR, "[data-test^='remove']")

    # ── Assertion helpers ─────────────────────────────────────
    def get_page_title(self) -> str:
        return self.get_text(self._PAGE_TITLE)

    def is_on_inventory_page(self) -> bool:
        return "inventory" in self.get_current_url()

    # ── Product interaction ────────────────────────────────────
    def get_product_names(self) -> list[str]:
        elements = self.find_all(self._PRODUCT_NAMES)
        return [el.text for el in elements]

    def get_product_prices(self) -> list[float]:
        elements = self.find_all(self._PRODUCT_PRICES)
        return [float(el.text.replace("$", "")) for el in elements]

    def get_product_count(self) -> int:
        return len(self.find_all(self._PRODUCT_ITEMS))

    def add_product_to_cart(self, product_name: str):
        """Find product by name and click its Add-to-Cart button."""
        items = self.find_all(self._PRODUCT_ITEMS)

        for item in items:
            name_el = item.find_element(
                By.CLASS_NAME,
                "inventory_item_name"
            )

            if name_el.text == product_name:
                btn = item.find_element(
                    By.CSS_SELECTOR,
                    "[data-test^='add-to-cart']"
                )
                btn.click()
                return

        raise ValueError(f"Product not found: {product_name}")

    def add_all_products_to_cart(self):
        buttons = self.find_all(self._ADD_TO_CART_BTNS)

        for btn in buttons:
            btn.click()

    def remove_first_product_from_cart(self):
        remove_buttons = self.find_all(self._REMOVE_BTNS)

        if remove_buttons:
            remove_buttons[0].click()

    def click_product_by_name(self, product_name: str):
        items = self.find_all(self._PRODUCT_NAMES)

        for item in items:
            if item.text == product_name:
                item.click()
                return

        raise ValueError(f"Product not found: {product_name}")

    # ── Cart ───────────────────────────────────────────────────
    def get_cart_count(self) -> int:
        if not self.is_displayed(self._CART_BADGE):
            return 0

        return int(self.get_text(self._CART_BADGE))

    def go_to_cart(self):
        self.click(self._CART_LINK)

    # ── Sorting ────────────────────────────────────────────────
    def sort_products(self, sort_value: str):
        """
        sort_value:
        'az'   = Name (A to Z)
        'za'   = Name (Z to A)
        'lohi' = Price (Low to High)
        'hilo' = Price (High to Low)
        """
        self.select_by_value(self._SORT_DROPDOWN, sort_value)

    # ── Navigation ─────────────────────────────────────────────
    def logout(self):
        self.click(self._BURGER_MENU)

        self.wait.for_element_visible(self._LOGOUT_LINK)

        self.click(self._LOGOUT_LINK)

        WebDriverWait(self.driver, 10).until(
            lambda d: "inventory" not in d.current_url
        )