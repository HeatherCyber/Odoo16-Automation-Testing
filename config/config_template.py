"""
Odoo 16 Automation Testing Configuration File Template

Please copy this file to config.py and modify the corresponding configuration values
"""

import os
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).parent.parent

# ==================== Odoo Configuration ====================
# Odoo instance URL
ODOO_URL = os.getenv("ODOO_URL", "http://localhost:8069")

# Database configuration
DATABASE = os.getenv("ODOO_DATABASE", "odoo")
USERNAME = os.getenv("ODOO_USERNAME", "admin")
PASSWORD = os.getenv("ODOO_PASSWORD", "admin")

# ==================== Browser Configuration ====================
# Browser type (Chrome, Firefox, Edge)
BROWSER = os.getenv("BROWSER", "Chrome")

# Whether to use headless mode
HEADLESS = os.getenv("HEADLESS", "False").lower() == "true"

# Browser window size
WINDOW_SIZE = (1920, 1080)

# Implicit wait time (seconds)
IMPLICIT_WAIT = 10

# Explicit wait timeout (seconds)
EXPLICIT_WAIT = 20

# ==================== WebDriver Configuration ====================
# Chrome WebDriver path (if using local driver)
CHROMEDRIVER_PATH = os.path.join(BASE_DIR, "drivers", "chromedriver")

# Whether to automatically download WebDriver
AUTO_DOWNLOAD_DRIVER = True

# WebDriver download directory
DRIVER_DOWNLOAD_DIR = os.path.join(BASE_DIR, "drivers")

# ==================== Test Configuration ====================
# Test data directory
TEST_DATA_DIR = os.path.join(BASE_DIR, "test_data")

# Test report directory
REPORT_DIR = os.path.join(BASE_DIR, "reports")

# Screenshot save directory
SCREENSHOT_DIR = os.path.join(BASE_DIR, "screenshots")

# Log level (DEBUG, INFO, WARNING, ERROR)
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Log file path
LOG_FILE = os.path.join(BASE_DIR, "logs", "test.log")

# ==================== Application Specific Configuration ====================

# Lunch app configuration
LUNCH_CONFIG = {
    "default_cash_amount": 100,
    "default_product_count": 2,
    "order_timeout": 30,
}

# Fleet app configuration
FLEET_CONFIG = {
    "default_license_plate": "TEST123",
    "default_driver": "admin",
    "vehicle_creation_timeout": 20,
}

# OM Hospital app configuration
HOSPITAL_CONFIG = {
    "default_patient_name": "Test Patient",
    "default_patient_age": 30,
    "default_doctor_name": "Test Doctor",
    "batch_doctor_count": 5,
}

# ==================== Test Environment Configuration ====================
# Test environment identifier
TEST_ENV = os.getenv("TEST_ENV", "local")

# Whether to enable verbose logging
VERBOSE_LOGGING = os.getenv("VERBOSE_LOGGING", "True").lower() == "true"

# Whether to save screenshots on failure
SAVE_FAILURE_SCREENSHOTS = True

# Whether to pause on test failure
PAUSE_ON_FAILURE = False

# ==================== Performance Configuration ====================
# Page load timeout (seconds)
PAGE_LOAD_TIMEOUT = 30

# Script execution timeout (seconds)
SCRIPT_TIMEOUT = 30

# Element search interval (seconds)
POLL_FREQUENCY = 0.5

# ==================== Validation Configuration ====================
def validate_config():
    """Validate configuration validity"""
    errors = []
    
    # Check necessary directories
    required_dirs = [TEST_DATA_DIR, REPORT_DIR, SCREENSHOT_DIR]
    for dir_path in required_dirs:
        if not os.path.exists(dir_path):
            try:
                os.makedirs(dir_path, exist_ok=True)
            except Exception as e:
                errors.append(f"Unable to create directory {dir_path}: {e}")
    
    # Check Odoo URL format
    if not ODOO_URL.startswith(("http://", "https://")):
        errors.append("ODOO_URL must start with http:// or https://")
    
    # Check browser type
    valid_browsers = ["Chrome", "Firefox", "Edge"]
    if BROWSER not in valid_browsers:
        errors.append(f"BROWSER must be one of: {', '.join(valid_browsers)}")
    
    if errors:
        raise ValueError("Configuration validation failed:\n" + "\n".join(errors))
    
    return True

# Automatically validate configuration
if __name__ == "__main__":
    try:
        validate_config()
        print("✅ Configuration validation passed")
    except ValueError as e:
        print(f"❌ Configuration validation failed: {e}")

