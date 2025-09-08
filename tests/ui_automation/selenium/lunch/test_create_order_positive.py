from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from tests.selenium.selenium_Login import login
from tests.selenium import config
import time

def test_create_orders_positive():
    # Initialize browser
    service = Service(config.CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service)

    # 1. Login to Odoo
    login(driver)
    print("🔑 Login successful")

    # 2. Open Lunch product page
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

    # Get all available products
    products = driver.find_elements(By.CLASS_NAME, "o_kanban_record")
    if not products:
        raise Exception("No products available for testing")

    # 3. Add first product to cart
    first_product = products[0]
    first_product_name = first_product.find_element(By.CLASS_NAME, "o_kanban_record_title").text.strip()
    first_product.click()
    print(f"🛒 Selected product: {first_product_name}")
    time.sleep(2)

    add_to_cart_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@name='add_to_cart']"))
    )
    add_to_cart_btn.click()
    print("➕ Added product to cart")
    expected_products = [first_product_name]
    time.sleep(2)

    # Wait for page to return to product list
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "o_kanban_record")))


    # 4. Add second product to cart
    second_product = products[1]
    second_product_name = second_product.find_element(By.CLASS_NAME, "o_kanban_record_title").text.strip()
    second_product.click()
    print(f"🛒 Selected product: {second_product_name}")
    time.sleep(2)

    add_to_cart_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@name='add_to_cart']"))
    )
    add_to_cart_btn.click()
    print("➕ Added product to cart")
    expected_products.append(second_product_name)
    time.sleep(2)

    # Wait for page to return to product list
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "o_kanban_record")))

    # 5. Place the order
    order_now_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn.btn-primary"))
    )
    order_now_btn.click()
    print("✅ Order submitted")
    time.sleep(2)

    # 6. Check My Order History

    # click "Manager" button
    my_lunch_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "button.dropdown-toggle[title='My Lunch']")
    ))
    my_lunch_button.click()
    print("✅ My Lunch button clicked")
    time.sleep(2)

    # click "My Order History" option
    my_order_history_option = WebDriverWait(driver, 10).until(EC.presence_of_element_located(
        (By.XPATH, "//a[@class='dropdown-item' and contains(text(), 'My Order History')]")
    ))
    my_order_history_option.click()
    print("✅ My Order History clicked")
    time.sleep(2)

    # 7. Check My Account History
    my_lunch_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "button.dropdown-toggle[title='My Lunch']")
    ))
    my_lunch_button.click()
    print("✅ My Lunch button clicked")
    time.sleep(2)

    # click "My Account History" option
    my_account_history_option = WebDriverWait(driver, 10).until(EC.presence_of_element_located(
        (By.XPATH, "//a[@class='dropdown-item' and contains(text(), 'My Account History')]")
    ))
    my_account_history_option.click()
    print("✅ My Account History clicked")
    time.sleep(2)

    print("🎉 Success! Order confirmed!")

    time.sleep(3)
    driver.quit()


if __name__ == "__main__":
    test_create_orders_positive()