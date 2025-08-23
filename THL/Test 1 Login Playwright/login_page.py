from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    @property
    def email_input(self):
        return self.page.locator('#email')

    @property
    def password_input(self):
        return self.page.locator('#password')

    @property
    def show_password_checkbox(self):
        return self.page.locator('input[type=checkbox]')

    @property
    def login_button(self):
        return self.page.locator('button[type=submit]')

    # @property
    # def forgot_password_link(self):
    #     return self.page.locator('a.btn.btn-link')

    def fill_email(self, email: str):
        self.email_input.fill(email)

    def fill_password(self, password: str):
        self.password_input.fill(password)

    def click_show_password(self):
        self.show_password_checkbox.click()

    def click_login(self):
        self.login_button.click()

    def is_login_button_enabled(self):
        return self.login_button.is_enabled()