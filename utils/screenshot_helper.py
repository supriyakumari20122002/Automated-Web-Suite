"""
utils/screenshot_helper.py
Captures screenshots on test failure and saves them to reports/screenshots/.
"""

import os
import logging
from datetime import datetime

from config.config import Config

logger = logging.getLogger(__name__)


class ScreenshotHelper:
    @staticmethod
    def capture(driver, test_name: str) -> str:
        """
        Save a PNG screenshot.
        Returns the full file path, or empty string on failure.
        """
        os.makedirs(Config.SCREENSHOTS_DIR, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in test_name)
        filename = f"{safe_name}_{timestamp}.png"
        filepath = os.path.join(Config.SCREENSHOTS_DIR, filename)

        try:
            driver.save_screenshot(filepath)
            logger.info(f"Screenshot saved: {filepath}")
            return filepath
        except Exception as exc:
            logger.warning(f"Could not capture screenshot: {exc}")
            return ""

    @staticmethod
    def capture_element(driver, element, test_name: str) -> str:
        """Capture only a specific WebElement."""
        os.makedirs(Config.SCREENSHOTS_DIR, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in test_name)
        filename = f"{safe_name}_element_{timestamp}.png"
        filepath = os.path.join(Config.SCREENSHOTS_DIR, filename)

        try:
            element.screenshot(filepath)
            return filepath
        except Exception as exc:
            logger.warning(f"Could not capture element screenshot: {exc}")
            return ""
