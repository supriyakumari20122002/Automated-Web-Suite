"""
pages/checkout_page.py
Page Object covering both Checkout Step One (info form) and Step Two (summary).
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # ── Step One locators ──────────────────────────────────────
    _FIRST_NAME   = (By.ID, "first-name")
    _LAST_NAME    = (By.ID, "last-name")
    _POSTAL_CODE  = (By.ID, "postal-code")
    _CONTINUE_BTN = (By.ID, "continue")
    _CANCEL_BTN   = (By.ID, "cancel")
    _ERROR_MSG    = (By.CSS_SELECTOR, "[data-test='error']")

    # ── Step Two locators ──────────────────────────────────────
    _SUMMARY_ITEMS       = (By.CLASS_NAME, "cart_item")
    _ITEM_TOTAL_LABEL    = (By.CLASS_NAME, "summary_subtotal_label")
    _TAX_LABEL           = (By.CLASS_NAME, "summary_tax_label")
    _TOTAL_LABEL         = (By.CLASS_NAME, "summary_total_label")
    _FINISH_BTN          = (By.ID, "finish")
    _SUMMARY_ITEM_NAMES  = (By.CLASS_NAME, "inventory_item_name")

    # ── Complete page locators ─────────────────────────────────
    _COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    _COMPLETE_TEXT   = (By.CLASS_NAME, "complete-text")
    _BACK_HOME_BTN   = (By.ID, "back-to-products")

    # ── Step One actions ───────────────────────────────────────
    def fill_checkout_info(self, first_name: str, last_name: str, postal_code: str):
        self.type_text(self._FIRST_NAME, first_name)
        self.type_text(self._LAST_NAME, last_name)
        self.type_text(self._POSTAL_CODE, postal_code)

    def click_continue(self):
        self.click(self._CONTINUE_BTN)

    def click_cancel(self):
        self.click(self._CANCEL_BTN)

    def get_error_message(self) -> str:
        return self.get_text(self._ERROR_MSG)

    def is_error_displayed(self) -> bool:
        return self.is_displayed(self._ERROR_MSG)

    # ── Step Two getters ───────────────────────────────────────
    def get_item_total(self) -> float:
        text = self.get_text(self._ITEM_TOTAL_LABEL)
        # "Item total: $29.99" → 29.99
        return float(text.split("$")[-1])

    def get_tax(self) -> float:
        text = self.get_text(self._TAX_LABEL)
        return float(text.split("$")[-1])

    def get_total(self) -> float:
        text = self.get_text(self._TOTAL_LABEL)
        return float(text.split("$")[-1])

    def get_summary_item_names(self) -> list[str]:
        return [el.text for el in self.find_all(self._SUMMARY_ITEM_NAMES)]

    def finish_order(self):
        self.click(self._FINISH_BTN)

    # ── Complete page ──────────────────────────────────────────
    def get_complete_header(self) -> str:
        return self.get_text(self._COMPLETE_HEADER)

    def get_complete_text(self) -> str:
        return self.get_text(self._COMPLETE_TEXT)

    def go_back_home(self):
        self.click(self._BACK_HOME_BTN)
