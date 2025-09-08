from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from tests.selenium.selenium_Login import login
from tests.selenium import config
import time


def test_positive_create_vehicle():
    print("🔧 Initializing WebDriver...")
    service = Service(config.CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service)

    try:
        print("🔐 Logging in to Odoo...")
        login(driver)

        # Open the vehicle creation page
        print("📄 Navigating to the vehicle creation page...")
        driver.get("http://localhost:8069/web#action=131&model=fleet.vehicle&view_type=kanban&cids=1&menu_id=98")
        time.sleep(2)

        # Wait for and click the "Create" button
        print("🆕 Clicking the 'Create' button...")
        new_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.o-kanban-button-new")))
        new_btn.click()
        time.sleep(2)

        # Select model/brand from dropdown
        print("🚘 Selecting vehicle model...")
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div[name='model_id'] .o_input_dropdown")))
        model_input = driver.find_element(By.CSS_SELECTOR, "div[name='model_id'] .o_input_dropdown")
        model_input.click()
        time.sleep(2)
        option = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//ul[contains(@class,'ui-autocomplete')]//li[2]"))
        )
        option.click()
        time.sleep(2)

        # Enter license plate
        print("🔢 Entering license plate number...")
        license_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[name='license_plate'] input.o_input"))
        )
        license_input.click()
        time.sleep(1)
        license_input.send_keys("LA66666")
        time.sleep(2)

        # Select driver
        print("👤 Selecting driver...")
        driver_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "div[name='driver_id'] .o_input_dropdown"))
        )
        driver_input.click()
        time.sleep(2)

        admin_option = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//ul[contains(@class,'ui-autocomplete')]//li[1]"))
        )
        admin_option.click()
        time.sleep(2)

        # Save the new vehicle
        print("💾 Clicking 'Save' button...")
        save_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.o_form_button_save"))
        )
        save_button.click()
        time.sleep(2)

        # Confirm success
        print("✅ Verifying creation success...")
        success = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//span[contains(., 'LA66666')]"))
        )
        assert success is not None

        print("🎉 Vehicle created successfully!")

    finally:
        print("🧹 Closing WebDriver...")
        driver.quit()


if __name__ == "__main__":
    test_positive_create_vehicle()
