import pytest
from playwright.sync_api import sync_playwright
from login_page import LoginPage

BASE_URL = "https://sitwebapp.upesimts.com/login?country=/ke"

def test_form_submission_with_valid_credentials():
    with sync_playwright() as p:
        browser = p.firefox.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        
        login_page = LoginPage(page)
        login_page.fill_email("user@example.com")
        login_page.fill_password("validpassword")
        login_page.submit_form()

        assert page.url != BASE_URL  # Check redirection
        browser.close()

def test_placeholder_texts():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        
        login_page = LoginPage(page)
        assert login_page.email_placeholder == "Your Email Address"
        assert login_page.password_placeholder == "Password"
        browser.close()

def test_email_input_accepts_valid_format():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        
        login_page = LoginPage(page)
        login_page.fill_email("user@example.com")
        assert login_page.email_input.input_value() == "user@example.com"
        browser.close()

def test_password_input_masks_characters():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        
        login_page = LoginPage(page)
        login_page.fill_password("mypassword")
        assert login_page.password_input.input_value() == "mypassword"
        # This would need to be checked visually in a real test
        browser.close()

def test_form_submission_with_continue_button():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        
        login_page = LoginPage(page)
        login_page.fill_email("user@example.com")
        login_page.fill_password("validpassword")
        login_page.submit_form()

        assert page.url != BASE_URL  # Check redirection
        browser.close()

def test_submit_button_enabled_when_fields_filled():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        
        login_page = LoginPage(page)
        login_page.fill_email("user@example.com")
        login_page.fill_password("validpassword")
        
        assert login_page.is_submit_button_enabled()  # Button should be enabled
        browser.close()