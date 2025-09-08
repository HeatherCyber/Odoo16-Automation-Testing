from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from tests.selenium.selenium_Login import login
from tests.selenium import config
import time

def test_create_orders_negative():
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
    first_product = products[4]
    first_product_name = first_product.find_element(By.CLASS_NAME, "o_kanban_record_title").text.strip()
    first_product.click()
    print(f"🛒 Selected product: {first_product_name}")
    time.sleep(3)

    add_to_cart_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@name='add_to_cart']"))
    )
    add_to_cart_btn.click()
    print("➕ Added product to cart")
    expected_products = [first_product_name]
    time.sleep(3)

    # Wait for page to return to product list
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "o_kanban_record")))


    # 4. Add second product to cart
    second_product = products[2]
    second_product_name = second_product.find_element(By.CLASS_NAME, "o_kanban_record_title").text.strip()
    second_product.click()
    print(f"🛒 Selected product: {second_product_name}")
    time.sleep(3)

    add_to_cart_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@name='add_to_cart']"))
    )
    add_to_cart_btn.click()
    print("➕ Added product to cart")
    expected_products.append(second_product_name)
    time.sleep(3)

    # Wait for page to return to product list
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "o_kanban_record")))

    # process the quantity of products
    # Get the to order products list
    items = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located(
            (By.XPATH, "//ul[contains(@class,'o_lunch_widget_lines')]/li")
        )
    )

    # deduct the quantity of the first product to 0
    first_minus = WebDriverWait(items[0], 5).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.fa-minus-circle"))
    )
    first_minus.click()
    print(f"🛒 Deducted first product to 0")
    time.sleep(3)

    # add the quantity of the second product to 8
    second_plus = WebDriverWait(items[1], 5).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.fa-plus-circle"))
    )
    for _ in range(7):
        second_plus.click()
        time.sleep(3)
    print(f"🛒 Added second product to 8")

    # 5. Place the order
    order_now_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn.btn-primary"))
    )
    order_now_btn.click()
    print("✅ Order submitted")
    time.sleep(3)

    # 5. Verify order confirmation
    try:
        error_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//p[contains(text(), 'Your wallet does not contain enough money')]")))

        print("🚨 Validation error detected:", error_element.text)
        time.sleep(3)
        ok_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, "(//div[@class='modal-content']//button)[2]")
            )
        )
        ok_button.click()
        time.sleep(3)
        print("✅ Test case passed: Order exceeding limit was successfully restricted by the system.")

    except Exception as e:
        print(f"❌ Order verification failed: {str(e)}")
        raise

    finally:
        time.sleep(3)
        driver.quit()


if __name__ == "__main__":
    test_create_orders_negative()