import pytest
from playwright.sync_api import Page
from login_page import LoginPage

BASE_URL = "https://sit-portal.trackinghub.co.ke/"

@pytest.fixture
def login_page(page: Page):
    page.goto(BASE_URL)
    return LoginPage(page)

def test_successful_login(login_page):
    login_page.fill_email("grace.gitungo@switchlinkafrica.co.ke")
    login_page.fill_password("grace1234")
    login_page.click_login()
    assert login_page.page.url == "https://sit-portal.trackinghub.co.ke/home2"

def test_show_password_feature(login_page):
    login_page.fill_password("grace1234")
    login_page.click_show_password()
    assert login_page.password_input.input_value() == "grace1234"

# def test_forgot_password_redirect(login_page):
#     login_page.forgot_password_link.click()
#     assert login_page.page.url == "https://sit-portal.trackinghub.co.ke/password/reset"

# def test_email_input_validation(login_page):
#     login_page.fill_email("invalid-email")
#     assert login_page.email_input.evaluate("input.checkValidity()") == False

# def test_password_minimum_length(login_page):
#     login_page.fill_password("123")
#     assert login_page.password_input.evaluate("input.checkValidity()") == False

# def test_email_focus_on_load(login_page):
#     assert login_page.email_input.evaluate("input === document.activeElement")

# def test_login_button_enabled_state(login_page):
#     login_page.fill_email("valid@example.com")
#     login_page.fill_password("validpassword")
#     assert login_page.is_login_button_enabled() == True

# def test_invalid_email_format(login_page):
#     login_page.fill_email("invalid email")
#     login_page.fill_password("validpassword")
#     login_page.click_login()
#     assert login_page.page.locator('text=Invalid email format').is_visible()

# def test_short_password_error(login_page):
#     login_page.fill_email("valid@example.com")
#     login_page.fill_password("123")
#     login_page.click_login()
#     assert login_page.page.locator('text=Password must be at least 6 characters').is_visible()

def test_empty_fields_validation(login_page):
    login_page.click_login()
    assert login_page.page.locator('text=This field is required').count() == 2

def test_show_password_empty_field(login_page):
    login_page.click_show_password()
    assert login_page.password_input.input_value() == ""

def test_login_unregistered_email(login_page):
    login_page.fill_email("unregistered@example.com")
    login_page.fill_password("validpassword")
    login_page.click_login()
    assert login_page.page.locator('text=User not found').is_visible()

def test_invalid_characters_in_email(login_page):
    login_page.fill_email("invalid email@")
    login_page.fill_password("grace1234")
    assert not login_page.is_login_button_enabled()

def test_autofill_login(login_page):
    login_page.page.fill('#email', 'grace.gitungo@switchlinkafrica.co.ke')
    login_page.page.fill('#password', 'grace1234')
    login_page.click_login()
    assert login_page.page.url == "https://sit-portal.trackinghub.co.ke/home2"

def test_rapid_input_handling(login_page):
    login_page.fill_email("grace.gitungo@switchlinkafrica.co.ke")
    login_page.fill_password("grace1234")
    login_page.click_login()
    assert login_page.page.url == "https://sit-portal.trackinghub.co.ke/home2"

def test_different_password_for_existing_email(login_page):
    login_page.fill_email("grace.gitungo@switchlinkafrica.co.ke")
    login_page.fill_password("wrongpassword")
    login_page.click_login()
    assert login_page.page.locator('text=Incorrect password').is_visible()

def test_accessibility_with_screen_reader(login_page):
    assert login_page.email_input.evaluate("input.getAttribute('aria-label')") == "Email"
    assert login_page.password_input.evaluate("input.getAttribute('aria-label')") == "Password"

def test_keyboard_navigation(login_page):
    login_page.email_input.focus()
    assert login_page.email_input.is_focused()
    login_page.password_input.focus()
    assert login_page.password_input.is_focused()

def test_responsive_form(login_page):
    page = login_page.page
    page.set_viewport_size({"width": 375, "height": 667})  # Mobile
    login_page.fill_email("grace.gitungo@switchlinkafrica.co.ke")
    login_page.fill_password("grace1234")
    login_page.click_login()
    assert page.url == "https://sit-portal.trackinghub.co.ke/home2"

    page.set_viewport_size({"width": 768, "height": 1024})  # Tablet
    login_page.fill_email("grace.gitungo@switchlinkafrica.co.ke")
    login_page.fill_password("grace1234")
    login_page.click_login()
    assert page.url == "https://sit-portal.trackinghub.co.ke/home2"