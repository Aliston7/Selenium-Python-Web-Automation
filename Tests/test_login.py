
from Pages.login_page import LoginPage



def test_valid_login(driver):
# 1. Setup
    login_page = LoginPage(driver)

# 2. Act
    login_page.load()
    login_page.enter_username("Admin")
    login_page.enter_password("admin123") # Note: lowercase 'a'
    login_page.click_login()

# 3. Assert (The Proof)
    assert login_page.is_dashboard_displayed(), "Login failed: Dashboard not loaded!"
    print("Login successful! Closing browser...")


def test_invalid_login(driver):
    failed_login_page = LoginPage(driver)

    failed_login_page.load()
    failed_login_page.enter_username("Admin")
    failed_login_page.enter_password("wrongadmin123") # Note: lowercase 'a'
    failed_login_page.click_login()


    assert failed_login_page.get_error_message() == "Invalid credentials", "The error message was wrong!"


def test_forgot_password(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.click_forgot_password()

    assert login_page.is_reset_password_page_displayed() , "Page not found"


