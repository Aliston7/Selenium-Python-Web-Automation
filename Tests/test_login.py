from selenium import webdriver
from Pages.login_page import LoginPage
import time
from selenium.webdriver.chrome.options import Options


chrome_options = Options()
chrome_options.add_argument("--headless")


def test_valid_login():
# 1. Setup
    driver = webdriver.Chrome(options=chrome_options)
    login_page = LoginPage(driver)

# 2. Act
    try:
        login_page.load()
        login_page.enter_username("Admin")
        login_page.enter_password("admin123") # Note: lowercase 'a'
        login_page.click_login()

# 3. Assert (The Proof)
        assert login_page.is_dashboard_displayed(), "Login failed: Dashboard not loaded!"
        
        print("Login successful! Closing browser...")

# 4. Teardown
    
    finally:
        
        driver.quit()

def test_invalid_login():
    driver = webdriver.Chrome(options=chrome_options)
    failed_login_page = LoginPage(driver)

    try:
        failed_login_page.load()
        failed_login_page.enter_username("Admin")
        failed_login_page.enter_password("wrongadmin123") # Note: lowercase 'a'
        failed_login_page.click_login()

        assert failed_login_page.get_error_message() == "Invalid credentials", "The error message was wrong!"

    finally:
        driver.quit()

