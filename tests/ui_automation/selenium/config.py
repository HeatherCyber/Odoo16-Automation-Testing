# tests/selenium/config.py
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ODOO_URL = "http://localhost:8069"
DATABASE = "odoo"
USERNAME = "admin"
PASSWORD = "admin"
CHROMEDRIVER_PATH = os.path.join(BASE_DIR, "..", "..", "drivers", "chromedriver")