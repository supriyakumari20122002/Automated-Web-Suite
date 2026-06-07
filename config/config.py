"""
config/config.py
Central configuration for the test suite.
All environment-specific settings live here.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # ── Base URLs ──────────────────────────────────────────────
    BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
    API_BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")

    # ── Browser ────────────────────────────────────────────────
    BROWSER = os.getenv("BROWSER", "chrome")          # chrome | firefox | edge
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    WINDOW_SIZE = (1920, 1080)

    # ── Timeouts (seconds) ─────────────────────────────────────
    IMPLICIT_WAIT = 5
    EXPLICIT_WAIT = 15
    PAGE_LOAD_TIMEOUT = 30

    # ── Test Credentials ───────────────────────────────────────
    VALID_USERNAME = os.getenv("VALID_USERNAME", "standard_user")
    VALID_PASSWORD = os.getenv("VALID_PASSWORD", "secret_sauce")
    LOCKED_USERNAME = "locked_out_user"
    PROBLEM_USERNAME = "problem_user"

    # ── Reports ────────────────────────────────────────────────
    REPORTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")
    SCREENSHOTS_DIR = os.path.join(REPORTS_DIR, "screenshots")

    # ── Retry ──────────────────────────────────────────────────
    MAX_RETRIES = 2


class TestData:
    """Static test data used across tests."""

    PRODUCT_SORT_OPTIONS = ["az", "za", "lohi", "hilo"]

    CHECKOUT_INFO = {
        "first_name": "John",
        "last_name": "Doe",
        "postal_code": "10001",
    }

    EXPECTED_PRODUCTS = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Fleece Jacket",
        "Sauce Labs Onesie",
        "Test.allTheThings() T-Shirt (Red)",
    ]
