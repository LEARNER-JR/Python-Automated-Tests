# login_page.py
from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    @property
    def email_input(self):
        return self.page.locator('input[name="email"]')

    @property
    def password_input(self):
        return self.page.locator('input[name="password"]')

    @property
    def submit_button(self):
        return self.page.locator('button[type="submit"]')

    @property
    def email_placeholder(self):
        return self.email_input.get_attribute('placeholder')

    @property
    def password_placeholder(self):
        return self.password_input.get_attribute('placeholder')

    def fill_email(self, email: str):
        self.email_input.fill(email)

    def fill_password(self, password: str):
        self.password_input.fill(password)

    def submit_form(self):
        self.submit_button.click()

    def is_submit_button_enabled(self):
        return self.submit_button.is_enabled()