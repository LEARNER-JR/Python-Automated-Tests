# test_login.py
import unittest
from selenium import webdriver
from page_objects import LoginPage

class TestLogin(unittest.TestCase):
    BASE_URL = "https://sit-portal.trackinghub.co.ke/"

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get(self.BASE_URL)

    def tearDown(self):
        self.driver.quit()

    def test_valid_login(self):
        login_page = LoginPage(self.driver)
        login_page.enter_email("grace.gitungo@switchlinkafrica.co.ke")
        login_page.enter_password("grace1234")
        login_page.submit_form()
        self.assertIn("Dashboard", self.driver.title)  # Adjust based on expected title after login

    def test_forgot_password_redirect(self):
        login_page = LoginPage(self.driver)
        login_page.forgot_password_link.click()
        self.assertIn("Reset Password", self.driver.title)  # Adjust based on expected title

    def test_show_password(self):
        login_page = LoginPage(self.driver)
        login_page.enter_password("mypassword")
        login_page.check_show_password()
        self.assertEqual(login_page.password_input.get_attribute('type'), 'text')
        login_page.check_show_password()
        self.assertEqual(login_page.password_input.get_attribute('type'), 'password')

    def test_success_message_on_login(self):
        login_page = LoginPage(self.driver)
        login_page.enter_email("grace.gitungo@switchlinkafrica.co.ke")
        login_page.enter_password("grace1234")
        login_page.submit_form()
        self.assertTrue(self.driver.find_element(By.CLASS_NAME, "success-message").is_displayed())  # Adjust selector

    def test_email_field_validation(self):
        login_page = LoginPage(self.driver)
        login_page.enter_email("invalid_email_format")
        login_page.submit_form()
        self.assertTrue(self.driver.find_element(By.CLASS_NAME, "error-message").is_displayed())  # Adjust selector

    def test_incorrect_credentials(self):
        login_page = LoginPage(self.driver)
        login_page.enter_email("wrong_email@example.com")
        login_page.enter_password("wrongpassword")
        login_page.submit_form()
        self.assertTrue(self.driver.find_element(By.CLASS_NAME, "error-message").is_displayed())  # Adjust selector

    def test_empty_fields_validation(self):
        login_page = LoginPage(self.driver)
        login_page.submit_form()
        self.assertTrue(self.driver.find_element(By.CLASS_NAME, "error-message").is_displayed())  # Adjust selector

    def test_invalid_email_format(self):
        login_page = LoginPage(self.driver)
        login_page.enter_email("user@domain")
        login_page.submit_form()
        self.assertTrue(self.driver.find_element(By.CLASS_NAME, "error-message").is_displayed())  # Adjust selector

    def test_short_password(self):
        login_page = LoginPage(self.driver)
        login_page.enter_password("12345")
        login_page.submit_form()
        self.assertTrue(self.driver.find_element(By.CLASS_NAME, "error-message").is_displayed())  # Adjust selector

    def test_show_password_with_empty_field(self):
        login_page = LoginPage(self.driver)
        login_page.check_show_password()
        self.assertEqual(login_page.password_input.get_attribute('type'), 'password')

    def test_nonexistent_email(self):
        login_page = LoginPage(self.driver)
        login_page.enter_email("nonexistent@example.com")
        login_page.enter_password("any_password")
        login_page.submit_form()
        self.assertTrue(self.driver.find_element(By.CLASS_NAME, "error-message").is_displayed())  # Adjust selector

    def test_multiple_incorrect_logins(self):
        login_page = LoginPage(self.driver)
        for _ in range(5):
            login_page.enter_email("wrong_email@example.com")
            login_page.enter_password("wrongpassword")
            login_page.submit_form()
        self.assertTrue(self.driver.find_element(By.CLASS_NAME, "lockout-message").is_displayed())  # Adjust selector

    def test_session_timeout(self):
        login_page = LoginPage(self.driver)
        login_page.enter_email("grace.gitungo@switchlinkafrica.co.ke")
        login_page.enter_password("grace1234")
        login_page.submit_form()
        # Simulate waiting for session timeout
        import time
        time.sleep(300)  # Adjust based on actual timeout duration
        self.assertIn("Session Expired", self.driver.page_source)  # Adjust based on expected message

    def test_special_characters_in_password(self):
        login_page = LoginPage(self.driver)
        login_page.enter_email("grace.gitungo@switchlinkafrica.co.ke")
        login_page.enter_password("p@ssw0rd!")
        login_page.submit_form()
        self.assertIn("Dashboard", self.driver.title)  # Adjust based on expected title after login

    def test_responsive_layout(self):
        screen_sizes = [(375, 667), (768, 1024), (1366, 768)]  # Mobile, Tablet, Desktop
        for width, height in screen_sizes:
            self.driver.set_window_size(width, height)
            self.driver.get(self.BASE_URL)
            self.assertTrue(self.driver.find_element(By.CLASS_NAME, "form-group").is_displayed())  # Adjust based on layout check

if __name__ == "__main__":
    unittest.main()