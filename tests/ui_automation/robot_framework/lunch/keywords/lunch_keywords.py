from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from tests.selenium import config
from tests.selenium.selenium_Login import login
import time


class LunchKeywords:

    # ====== Common Keywords ======
    def __init__(self):
            self.driver = None

    def login_to_odoo(self):
        service = Service(config.CHROMEDRIVER_PATH)
        self.driver = webdriver.Chrome(service=service)
        login(self.driver)


    def open_lunch_page(self):
        dropdown_button = self.driver.find_element(By.CSS_SELECTOR, "button.dropdown-toggle[title='Home Menu']")
        dropdown_button.click()
        time.sleep(3)

        lunch_option = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[data-menu-xmlid='lunch.menu_lunch']"))
        )
        lunch_option.click()
        time.sleep(3)

        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "o_kanban_record")))
        print("✅ Lunch product page loaded")
        time.sleep(3)


    # ====== Cash Moves Keywords ======
    def navigate_to_cash_moves(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[title='Manager']"))
        ).click()
        time.sleep(3)
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(., 'Cash Moves')]"))
        ).click()
        time.sleep(3)

    def create_cash_move(self, amount, description="Key-Driven Test Cash Move-"):
        # click 'new' button
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.o_list_button_add"))
        ).click()
        time.sleep(3)

        # input amount
        amount_field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "input#amount")))
        amount_field.clear()
        amount_field.send_keys(str(amount))
        time.sleep(3)

        # input description with timestamp
        desc_text = f"{description} {time.strftime('%Y-%m-%d %H:%M')}"
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "textarea#description"))).send_keys(desc_text)
        time.sleep(3)

        # save
        WebDriverWait(self.driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button.o_form_button_save"))).click()
        time.sleep(3)
        return desc_text

    # ====== Order Keywords ======
    def choose_product(self, product_index):
        products = self.driver.find_elements(By.CLASS_NAME, "o_kanban_record")
        if not products:
            raise ValueError("No products available")

        product = products[product_index]
        product_name = product.find_element(By.CLASS_NAME, "o_kanban_record_title").text.strip()
        product.click()
        time.sleep(3)
        return product_name

    def select_topping_option(self, topping_category, option_index):
        locator = f"[name='topping_ids_{topping_category}'] .form-check input"
        options = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, locator))
        )

        if not 0 <= option_index < len(options):
            raise IndexError(f"Option index {option_index} out of range (max: {len(options) - 1})")

        options[option_index].click()
        print(f"Selected option {option_index} in topping category {topping_category}")
        time.sleep(3)


    def add_product_to_cart(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@name='add_to_cart']"))).click()
        time.sleep(3)


    def place_order(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn.btn-primary"))).click()
        time.sleep(3)

    def open_today_orders(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[title='Manager']"))
        ).click()
        time.sleep(3)
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[data-menu-xmlid='lunch.lunch_order_menu_by_supplier']"))
        ).click()
        time.sleep(3)

    def send_orders(self):
        buttons = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located((By.NAME, "action_send_orders"))
        )

        for button in buttons:
            try:
                self.driver.execute_script("arguments[0].scrollIntoView();", button)
                WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(button))
                button.click()
                print("Clicked a Send Orders button")
                time.sleep(3)
            except Exception as e:
                print(f"Failed to click: {e}")
                continue

    def confirm_orders(self):
        buttons = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located((By.NAME, "action_confirm_orders"))
        )

        for button in buttons:
            try:
                button.click()
                print("Clicked a Confirm Orders button")
                time.sleep(3)
            except Exception as e:
                print(f"Failed to click: {e}")

    def send_notification(self):
        buttons = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located((By.NAME, "action_notify"))
        )

        for button in buttons:
            try:
                button.click()
                print("Send a notification")
                time.sleep(3)
            except Exception as e:
                print(f"Failed to click: {e}")

    def go_to_lunch_page(self):
        lunch_option = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[data-menu-xmlid='lunch.menu_lunch']"))
        )
        lunch_option.click()
        time.sleep(3)

    def open_my_order_history(self):
        self._open_dropdown("My Lunch")
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(., 'My Order History')]"))).click()
        time.sleep(3)

    def open_my_account_history(self):
        self._open_dropdown("My Lunch")
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(., 'My Account History')]"))).click()
        time.sleep(3)

    # ====== Validation Keywords ======
    def verify_cash_move_records(self):
        record_number=WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//span[contains(., 'Lunch Cashmove #')]")))
        return  record_number.text

    def verify_account_balance(self, expected_amount):
        try:
            # Locate balance element using XPath
            balance_element = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//div[contains(@class, 'd-flex') and contains(.//span, 'Your Account')]/span[last()]")
                )
            )

            # Extract and clean balance value
            balance_text = balance_element.text.replace('$', '').strip()
            actual_amount = float(balance_text)
            expected_amount_float = float(expected_amount)

            # Verify with 0.01 tolerance for floating point numbers
            if abs(actual_amount - expected_amount_float) <= 0.01:
                success_msg = f"✅ Balance verification PASSED | Expected: ${expected_amount_float:.2f}, Actual: ${actual_amount:.2f}"
                print(success_msg)
                return success_msg
            else:
                error_msg = f"❌ Balance verification FAILED | Expected: ${expected_amount_float:.2f}, Actual: ${actual_amount:.2f}"
                print(error_msg)
                raise AssertionError(error_msg)

        except Exception as e:
            error_msg = f"⚠️ Balance verification ERROR: {str(e)}"
            print(error_msg)
            raise

    # ====== Private Methods ======
    def _open_dropdown(self, title):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, f"button.dropdown-toggle[title='{title}']"))).click()
        time.sleep(3)