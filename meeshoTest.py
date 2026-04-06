import os
import time

import allure
from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

if not os.path.exists("Screenshot"):
    os.makedirs("Screenshot")

def setup_driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "9cfa64bb0121"  # Replace with your device id
    options.app_package = "com.meesho.supply"
    options.app_activity = "com.meesho.supply.default"
    options.automation_name = "UiAutomator2"
    options.no_reset = False
    options.full_reset = False
    options.new_command_timeout = 300

    driver = webdriver.Remote(
        command_executor="http://localhost:4723",
        options=options
    )
    return driver

def save_screenshot(driver, name):
    path = f"Screenshot/{name}.png"
    driver.save_screenshot(path)
    with open(path, "rb") as f:
        allure.attach(f.read(), name=name, attachment_type=allure.attachment_type.PNG)
    return path

locators = {
    "permission": "com.android.permissioncontroller:id/permission_allow_foreground_only_button",
    "skip_auth": '//android.widget.TextView[@text="Skip"]',
    "choose_language": '//android.widget.ImageView[@content-desc="ENGLISH"]',
    "offer_close": "com.meesho.supply:id/autoTriggerDismissImgView",
    "search_box": "com.meesho.supply:id/query_edit_text",
    "click_outside": "com.meesho.supply:id/search_recycler_view",
    "click_first_search_option":  '(//android.widget.TextView[@resource-id="com.meesho.supply:id/list_item_title"])[1]',
    "first_product": '(//android.view.ViewGroup[@resource-id="com.meesho.supply:id/item_catalog_card_v3"])[1]',
    "buy_now": 'com.meesho.supply:id/primary_cta'
}

def test_open_meesho_and_search():
    driver = setup_driver()
    wait = WebDriverWait(driver, 20)

    try:
        wait.until(EC.presence_of_element_located((By.ID, locators['permission']))).click()
    except:
        print("No permission popup")

    try:
        wait.until(EC.presence_of_element_located((By.XPATH, locators['choose_language']))).click()
    except:
        print("Language already chosen")

    try:
        wait.until(EC.presence_of_element_located((By.XPATH, locators['skip_auth']))).click()
    except:
        print("No skip auth button")

    try:
        wait.until(EC.presence_of_element_located((By.ID, locators['offer_close']))).click()
    except:
        print("No offer popup")

    wait.until(EC.presence_of_element_located((By.ID, locators['search_box']))).click()

    try:
        wait.until(EC.presence_of_element_located((By.ID, locators['click_outside']))).click()
    except:
        pass

    search_input = wait.until(EC.presence_of_element_located((By.ID, locators['search_box'])))
    search_input.send_keys("watch")
    time.sleep(1)
    search_first_option = wait.until(EC.presence_of_element_located((By.XPATH, locators['click_first_search_option'])))
    search_first_option.click()

    first_product = wait.until(EC.presence_of_element_located((By.XPATH, locators['first_product'])))

    # Take screenshot of search results
    save_screenshot(driver, "Search_Results")

    print("Test completed: Meesho app opened and search performed")
    driver.quit()


def test_search_and_click_buy_now_first_product():
    driver = setup_driver()
    wait = WebDriverWait(driver, 20)

    try:
        wait.until(EC.presence_of_element_located((By.ID, locators['permission']))).click()
    except:
        print("No permission popup")

    try:
        wait.until(EC.presence_of_element_located((By.XPATH, locators['choose_language']))).click()
    except:
        print("Language already chosen")

    try:
        wait.until(EC.presence_of_element_located((By.XPATH, locators['skip_auth']))).click()
    except:
        print("No skip auth button")

    try:
        wait.until(EC.presence_of_element_located((By.ID, locators['offer_close']))).click()
    except:
        print("No offer popup")

    wait.until(EC.presence_of_element_located((By.ID, locators['search_box']))).click()

    try:
        wait.until(EC.presence_of_element_located((By.ID, locators['click_outside']))).click()
    except:
        pass

    search_input = wait.until(EC.presence_of_element_located((By.ID, locators['search_box'])))
    search_input.send_keys("watch")
    time.sleep(1)
    search_first_option = wait.until(EC.presence_of_element_located((By.XPATH, locators['click_first_search_option'])))
    search_first_option.click()

    first_product = wait.until(EC.presence_of_element_located((By.XPATH, locators['first_product'])))
    first_product.click()

    add_to_cart_btn = wait.until(EC.presence_of_element_located((By.ID, locators['buy_now'])))
    add_to_cart_btn.click()

    driver.implicitly_wait(20)

    save_screenshot(driver, "Cart_Page")

    print("Scenario completed: Product added to cart")
    driver.quit()