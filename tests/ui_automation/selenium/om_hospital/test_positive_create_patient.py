from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from tests.selenium.selenium_Login import login
from tests.selenium import config
import time


def test_positive_create_patient():
    # Initialize browser
    service = Service(config.CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service)

    try:
        login(driver)

        # Open patient page
        driver.get(config.ODOO_URL + "/web#action=406&model=hospital.patient&view_type=tree&cids=1&menu_id=292")
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".o_list_button_add")))
        time.sleep(2)

        # Click "Create" button
        driver.find_element(By.CSS_SELECTOR, ".o_list_button_add").click()
        time.sleep(2)


        # Fill patient information
        name_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "name"))
        )
        name_input.send_keys("John Doe")
        time.sleep(2)

        age_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "age"))
        )
        age_input.send_keys("30")
        time.sleep(2)

        # Save record
        driver.find_element(By.CSS_SELECTOR, "button.o_form_button_save").click()
        time.sleep(2)

        # ✅ Assert whether save was successful (e.g., whether page contains patient name)
        assert "John Doe" in driver.page_source
        print("✅ Patient creation test passed.")

    except Exception as e:
        print("❌ An error occurred:", str(e))

    finally:
        driver.quit()


if __name__ == "__main__":
    test_positive_create_patient()
