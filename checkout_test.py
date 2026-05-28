from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
wait = WebDriverWait(driver, 15)

print("Starting Checkout Tests...")

# TC-001: Login
print("\n--- TC-001: Login ---")
driver.get("https://www.s3aucedemo.com")
time.sleep(3)
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
time.sleep(3)
if "inventory" in driver.current_url:
    print("TC-001 PASSED: Login successful")
else:
    print("TC-001 FAILED")

# TC-002: Add to Cart
print("\n--- TC-002: Add Item to Cart ---")
try:
    add_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[text()='Add to cart']")))
    add_btn.click()
    time.sleep(2)
    cart = wait.until(EC.presence_of_element_located(
        (By.CLASS_NAME, "shopping_cart_badge")))
    if cart.text == "1":
        print("TC-002 PASSED: Item added to cart")
    else:
        print("TC-002 FAILED")
except Exception as e:
    print("TC-002 FAILED: " + str(e))

# TC-003: Open Cart
print("\n--- TC-003: Open Cart ---")
try:
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(2)
    if "cart" in driver.current_url:
        print("TC-003 PASSED: Cart opened successfully")
    else:
        print("TC-003 FAILED")
except Exception as e:
    print("TC-003 FAILED: " + str(e))

# TC-004: Checkout Form
print("\n--- TC-004: Checkout Form ---")
try:
    wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()
    time.sleep(2)
    driver.find_element(By.ID, "first-name").send_keys("Sandhya")
    driver.find_element(By.ID, "last-name").send_keys("K")
    driver.find_element(By.ID, "postal-code").send_keys("575001")
    driver.find_element(By.ID, "continue").click()
    time.sleep(2)
    if "checkout-step-two" in driver.current_url:
        print("TC-004 PASSED: Checkout form filled successfully")
    else:
        print("TC-004 FAILED")
except Exception as e:
    print("TC-004 FAILED: " + str(e))

# TC-005: Complete Order
print("\n--- TC-005: Complete Order ---")
try:
    wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()
    time.sleep(3)
    if "checkout-complete" in driver.current_url:
        print("TC-005 PASSED: Order completed successfully")
    else:
        print("TC-005 FAILED")
except Exception as e:
    print("TC-005 FAILED: " + str(e))

time.sleep(2)
driver.quit()
print("\nAll Checkout Tests Completed!")