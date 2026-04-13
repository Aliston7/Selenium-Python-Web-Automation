from selenium import webdriver
from selenium.webdriver.common.by import By
from Pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC





class LoginPage(BasePage) :
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://opensource-demo.orangehrmlive.com/"

        self.dashboard_header = (By.XPATH, "//h6[text()='Dashboard']")
        self.username_field = (By.NAME, "username")
        self.password_field = (By.NAME, "password")
        self.login_button = (By.CSS_SELECTOR, "[type = 'submit']")
        self.login_error = (By.CLASS_NAME, "oxd-alert-content-text")
        self.forgot_password = (By.XPATH, "//p[contains(normalize-space(), 'Forgot your password')]")
        self.reset_password_button = (By.XPATH, "//button[contains(normalize-space(), 'Reset Password')]")  
        
    def load(self):
        self.driver.get(self.url)

    def enter_username (self, username):
        user_input = self.wait.until(EC.visibility_of_element_located(self.username_field))
        user_input.send_keys(username)

    def enter_password (self, password):
        password_input = self.wait.until(EC.visibility_of_element_located(self.password_field))
        password_input.send_keys(password)

    def click_login (self):
        login_button_input = self.wait.until(EC.element_to_be_clickable(self.login_button))
        login_button_input.click()

    def is_dashboard_displayed(self):
        try:
        # Wait for the header to be visible
            return self.wait.until(EC.visibility_of_element_located(self.dashboard_header)).is_displayed()
        
    
        except:
            return False
    def get_error_message(self) :
        try:
            return self.wait.until(EC.visibility_of_element_located(self.login_error)).text
        
        except:
            return False
        
    def click_forgot_password(self):
        forgot_password_button = self.wait.until(EC.element_to_be_clickable(self.forgot_password))
        forgot_password_button.click()
        
    def is_reset_password_page_displayed(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.reset_password_button)).is_displayed()
        
        except:
            return False
