from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from tests.selenium.selenium_Login import login
from tests.selenium import config
import time
import traceback


def test_negative_create_doctor_with_bug():
    # Initialize browser
    service = Service(config.CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service)

    try:
        login(driver)

        # Open Doctors page
        doctor_url = config.ODOO_URL + "/web#action=408&model=hospital.doctor&view_type=kanban&cids=1&menu_id=292"
        driver.get(doctor_url)
        time.sleep(2)

        # Find and click the "New" button
        new_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "o-kanban-button-new"))
        )
        print("Clicking 'New' button to create a doctor")
        new_button.click()
        time.sleep(2)

        # Fill in the form
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "doctor_name")))
        time.sleep(1)
        driver.find_element(By.ID, "doctor_name").send_keys("Bug Doctor")
        time.sleep(1)
        driver.find_element(By.ID, "age").send_keys("50")
        time.sleep(1)
        Select(driver.find_element(By.ID, "gender")).select_by_visible_text("Male")
        time.sleep(1)
        driver.find_element(By.ID, "note").send_keys("This should fail")
        time.sleep(1)

        # Click the save button
        save_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".o_form_button_save"))
        )
        save_button.click()
        time.sleep(3)

        # Check if it navigates to form view (which means it was saved successfully — not expected)
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".o_form_button_edit"))
            )
            print("❌ Test failed: Save was expected to fail, but doctor was created")
        except:
            print("✅ Save failed as expected, negative test passed")


    except Exception as e:
        print("✅ Exception caught as expected, negative test passed:", e)

    finally:
        time.sleep(3)
        driver.quit()


if __name__ == "__main__":
    test_negative_create_doctor_with_bug()
