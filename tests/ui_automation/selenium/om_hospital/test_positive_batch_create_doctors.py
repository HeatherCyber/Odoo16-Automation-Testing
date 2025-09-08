from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from tests.selenium.selenium_Login import login
from tests.selenium import config
import time

def test_positive_batch_create_doctors():
    # Initialize browser
    service = Service(config.CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service)

    try:
        login(driver)

        doctor_url = config.ODOO_URL + "/web#action=408&model=hospital.doctor&view_type=kanban&cids=1&menu_id=292"

        # Predefined multiple sets of doctor data
        doctor_data_list = [
            {"name": "Dr. Bob Johnson", "age": "50", "gender": "Male", "note": "Dermatologist"},
            {"name": "Dr. Carol Lee", "age": "35", "gender": "Other", "note": "Pediatrician"},
            {"name": "Dr. David Kim", "age": "45", "gender": "Male", "note": "Neurologist"},
            {"name": "Dr. Emma Wang", "age": "38", "gender": "Female", "note": "Psychiatrist"}
        ]

        for doctor in doctor_data_list:
            driver.get(doctor_url)
            time.sleep(2)

            # Click "New" button
            new_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CLASS_NAME, "o-kanban-button-new"))
            )
            new_button.click()
            time.sleep(2)

            # Wait for form to load
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "doctor_name")))

            # Fill form
            driver.find_element(By.ID, "doctor_name").send_keys(doctor["name"])
            time.sleep(1)
            driver.find_element(By.ID, "age").send_keys(doctor["age"])
            time.sleep(1)

            gender_select = Select(driver.find_element(By.ID, "gender"))
            gender_select.select_by_visible_text(doctor["gender"])
            time.sleep(1)

            driver.find_element(By.ID, "note").send_keys(doctor["note"])
            time.sleep(1)

            # Save
            save_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, ".o_form_button_save"))
            )
            save_button.click()
            time.sleep(1)

            # Wait for page redirect success
            WebDriverWait(driver, 20).until(lambda d: "id=" in d.current_url)

            print(f"✅ Successfully created doctor: {doctor['name']}")
            time.sleep(1)

    except Exception as e:
        print("❌ Batch doctor creation failed:", e)

    finally:
        time.sleep(3)
        driver.quit()

if __name__ == "__main__":
    test_positive_batch_create_doctors()