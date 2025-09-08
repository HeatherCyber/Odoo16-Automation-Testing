from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from tests.selenium.selenium_Login import login
from tests.selenium import config
import time

def test_cash_move_positive():
    # Initialize browser
    service = Service(config.CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service)

    # Login to Odoo
    login(driver)
    print("🔑 Login successful")

    # Open Lunch product page
    dropdown_button = driver.find_element(By.CSS_SELECTOR, "button.dropdown-toggle[title='Home Menu']")
    dropdown_button.click()
    time.sleep(2)

    lunch_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a[data-menu-xmlid='lunch.menu_lunch']"))
    )
    lunch_option.click()
    time.sleep(2)

    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "o_kanban_record")))
    print("✅ Lunch product page loaded")
    time.sleep(2)

    # click "Manager" button
    manager_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "button.dropdown-toggle[title='Manager']")
    ))
    manager_button.click()
    print("✅ Manager button clicked")
    time.sleep(2)

    # click "Cash Moves" option
    cash_move_option = WebDriverWait(driver, 10).until(EC.presence_of_element_located(
        (By.XPATH, "//a[@class='dropdown-item' and contains(text(), 'Cash Moves')]")
    ))
    cash_move_option.click()
    print("✅ Cash Moves clicked")
    time.sleep(2)

    # wait for page loading
    WebDriverWait(driver, 10).until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "div.o_content")
    ))
    print("✅ Cash Moves page loaded successfully")
    time.sleep(2)

    # create new cash move
    new_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "button.o_list_button_add")
    ))
    new_button.click()
    print("✅ Creating new cash move record...")
    time.sleep(2)

    amount_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "input#amount")
    ))
    amount_field.clear()
    amount_field.send_keys("100")
    print("✅ input $100")
    time.sleep(2)

    description_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "textarea#description")
    ))
    description_text = "Selenium Test cash move-" + time.strftime("%Y-%m-%d %H:%M")
    description_field.send_keys(description_text)
    print(f"✅ Description added: {description_text}")
    time.sleep(2)

    # 6. click Save
    save_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "button.o_form_button_save.btn.btn-light")
    ))
    save_button.click()
    print("✅ Record Saved")
    time.sleep(2)


    try:
        # 7. verify cash move success
        record_title = WebDriverWait(driver, 10).until(EC.presence_of_element_located(
            (By.XPATH, "//span[contains(., 'Lunch Cashmove #')]")
        ))
        print(f"✅ Cash move success: {record_title.text}")
        time.sleep(2)

        # go back to cash moves page
        cash_moves_page = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "li.breadcrumb-item.o_back_button a[href='#']")
            )
        )
        cash_moves_page.click()

    except Exception as e:
        print(f"❌ Order verification failed: {str(e)}")
        raise

    # 8. go back to Lunch page
    lunch_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a[data-menu-xmlid='lunch.menu_lunch']"))
    )
    lunch_option.click()
    time.sleep(3)
    driver.quit()


if __name__ == "__main__":
    test_cash_move_positive()