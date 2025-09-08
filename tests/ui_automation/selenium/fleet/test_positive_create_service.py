from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from tests.selenium.selenium_Login import login
from tests.selenium import config
import time


def test_positive_create_service():
    print("🔧 Initializing WebDriver...")
    service = Service(config.CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service)

    try:
        print("🔐 Logging in to Odoo...")
        login(driver)

        # Open the vehicle creation page
        print("📄 Navigating to the vehicle creation page...")
        driver.get("http://localhost:8069/web#action=137&model=fleet.vehicle.log.services&view_type=list&cids=1&menu_id=98")
        time.sleep(2)

        # Wait for and click the "Create" button
        print("🆕 Clicking the 'Create' button...")
        new_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, " button.btn.btn-primary.o_list_button_add")))
        new_btn.click()
        time.sleep(2)

        # input Description
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "description")))
        description_input = driver.find_element(By.ID, "description")
        description_input.click()
        time.sleep(2)
        description_input.send_keys("Annual engine maintenance")
        time.sleep(2)
        print("description input")

        # input Service Type
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "service_type_id")))
        service_type_input = driver.find_element(By.ID, "service_type_id")
        service_type_input.click()
        time.sleep(2)
        service_type_input.send_keys(Keys.ENTER)
        print("service Type input")
        time.sleep(2)


        # input Cost
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "amount")))
        cost_input = driver.find_element(By.ID, "amount")
        cost_input.clear()
        time.sleep(2)
        cost_input.send_keys("250")
        print("cost input")
        time.sleep(2)

        #input vendor_id
        dropdown_btn = driver.find_element(By.ID, "vendor_id")
        dropdown_btn.click()
        time.sleep(2)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".ui-autocomplete"))
        )
        # choose the 3rd option（index from 0）
        third_option = driver.find_elements(By.CSS_SELECTOR, ".ui-autocomplete > li")[2]
        third_option.click()
        print("vendor input")
        time.sleep(2)

        # input Vehicle
        vehicle_input = driver.find_element(By.ID, "vehicle_id")
        vehicle_input.click()
        time.sleep(2)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".ui-autocomplete"))
        )
        # choose the second option（index from 0）
        first_option = driver.find_elements(By.CSS_SELECTOR, ".ui-autocomplete > li")[1]
        first_option.click()
        print("vehicle input")
        time.sleep(2)

        # input Driver
        driver_input = driver.find_element(By.ID, "purchaser_id")
        driver_input.click()
        time.sleep(2)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".ui-autocomplete"))
        )
        # choose the first option（index from 0）
        first_option = driver.find_elements(By.CSS_SELECTOR, ".ui-autocomplete > li")[0]
        first_option.click()
        print("driver input")
        time.sleep(2)

        # input Odometer
        odometer_input = driver.find_element(By.ID, "odometer")
        odometer_input.clear()
        time.sleep(2)
        odometer_input.send_keys("50000")
        print("odometer input")
        time.sleep(2)

        # input note
        note_input = driver.find_element(By.ID, "notes")
        note_input.click()
        time.sleep(2)
        note_input.send_keys("Changed synthetic oil and oil filter, checked brake system.")
        print("note input")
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
        success = driver.find_elements(By.XPATH,
                                               "//div[contains(@class, 'o_notification_manager') and contains(., 'saved')]")

        assert success is not None

        print("🎉 Service created successfully!")

    finally:
        print("🧹 Closing WebDriver...")
        driver.quit()


if __name__ == "__main__":
    test_positive_create_service()

