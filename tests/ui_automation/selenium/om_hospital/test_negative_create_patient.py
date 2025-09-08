from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from tests.selenium.selenium_Login import login
from tests.selenium import config
import time


def test_negative_create_patient_with_ir_sequence_bug():
    # Initialize browser
    service = Service(config.CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service)

    try:
        login(driver)

        # Open Patients page
        patient_url = config.ODOO_URL + "/web#action=406&model=hospital.patient&view_type=tree&cids=1&menu_id=292"
        driver.get(patient_url)
        time.sleep(2)

        # Click on "New" button to create a patient
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".o_list_button_add")))
        time.sleep(2)

        driver.find_element(By.CSS_SELECTOR, ".o_list_button_add").click()
        time.sleep(2)
        print("Clicking 'New' button to create a patient")
        time.sleep(2)

        # Try creating a patient where 'reference' is intentionally set to None (simulating ir.sequence bug)
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "name")))
        driver.find_element(By.ID, "name").send_keys("Patient with Sequence Bug")
        time.sleep(2)
        driver.find_element(By.ID, "age").send_keys("30")
        time.sleep(2)
        driver.find_element(By.ID, "note").send_keys("Missing reference due to ir.sequence bug")
        time.sleep(2)

        # Save the patient (this should trigger a NoneType error due to 'None' reference)
        save_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".o_form_button_save"))
        )
        save_button.click()
        time.sleep(3)

        # Check for error handling (expecting a NoneType error or some form of failure)
        try:
            # If the error occurs, it would typically show a validation message or a crash
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".o_field_invalid"))
            )
            print("❌ Test failed: No validation error for NoneType issue in 'reference'.")
        except:
            print("✅ Test passed: No validation error as expected due to bug.")

    except Exception as e:
        print("❌ Test failed:", e)

    finally:
        time.sleep(3)
        driver.quit()


if __name__ == "__main__":
    test_negative_create_patient_with_ir_sequence_bug()
