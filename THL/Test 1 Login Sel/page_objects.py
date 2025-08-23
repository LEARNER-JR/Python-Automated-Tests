# page_objects.py
from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    @property
    def email_input(self):
        return self.driver.find_element(By.ID, 'email')

    @property
    def password_input(self):
        return self.driver.find_element(By.ID, 'password')

    @property
    def show_password_checkbox(self):
        return self.driver.find_element(By.XPATH, "//input[@type='checkbox']")

    @property
    def login_button(self):
        return self.driver.find_element(By.XPATH, "//button[@type='submit']")

    @property
    def forgot_password_link(self):
        return self.driver.find_element(By.XPATH, "//a[contains(text(), 'Forgot Your Password?')]")

    @property
    def form(self):
        return self.driver.find_element(By.TAG_NAME, 'form')

    def enter_email(self, email):
        self.email_input.clear()
        self.email_input.send_keys(email)

    def enter_password(self, password):
        self.password_input.clear()
        self.password_input.send_keys(password)

    def check_show_password(self):
        self.show_password_checkbox.click()

    def submit_form(self):
        self.login_button.click()