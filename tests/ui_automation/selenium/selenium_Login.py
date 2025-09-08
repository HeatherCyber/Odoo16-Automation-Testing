from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from tests.selenium import config



def login(driver):


    try:
        # Open Odoo login page
        driver.get(config.ODOO_URL + "/web/login")
        print("Page title:", driver.title)

        # Wait for the login page to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "login"))
        )
        print("Login page loaded successfully")

        # Enter username
        username_field = driver.find_element(By.NAME, "login")
        username_field.clear()
        username_field.send_keys(config.USERNAME)
        print("Username entered:", config.USERNAME)
        time.sleep(3)

        # Enter password
        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys(config.PASSWORD)
        print("Password entered:", config.PASSWORD)
        time.sleep(3)

        # Submit login form
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()
        print("Login form submitted")
        time.sleep(3)

        # Wait for login to complete and check if redirected to the main page
        WebDriverWait(driver, 10).until(
            EC.url_contains("/web")
        )
        print("Login successful. Current URL:", driver.current_url)


    except Exception as e:
        print("Login failed:", str(e))
        raise e


