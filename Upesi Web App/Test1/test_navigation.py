import pytest
from playwright.sync_api import sync_playwright
from navigation_page import NavigationPage

BASE_URL = "https://sitwebapp.upesimts.com/money-transfer"

@pytest.fixture(scope="function")
def setup_browser():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        page = browser.new_page()
        yield page
        browser.close()

def test_navigate_to_dashboard(setup_browser):
    page = setup_browser
    page.goto(BASE_URL)
    navigation = NavigationPage(page)
    navigation.click_dashboard()
    assert page.url == f"{BASE_URL}/dashboard"

def test_navigate_to_profile(setup_browser):
    page = setup_browser
    page.goto(BASE_URL)
    navigation = NavigationPage(page)
    navigation.click_profile()
    assert page.url == f"{BASE_URL}/profile"

def test_navigate_to_transactions(setup_browser):
    page = setup_browser
    page.goto(BASE_URL)
    navigation = NavigationPage(page)
    navigation.click_transactions()
    assert page.url == f"{BASE_URL}/transactions"

def test_navigate_to_manage_beneficiaries(setup_browser):
    page = setup_browser
    page.goto(BASE_URL)
    navigation = NavigationPage(page)
    navigation.click_manage_beneficiaries()
    assert page.url == f"{BASE_URL}/manage-beneficiaries"

def test_navigate_to_money_request_list(setup_browser):
    page = setup_browser
    page.goto(BASE_URL)
    navigation = NavigationPage(page)
    navigation.click_money_request_list()
    assert page.url == f"{BASE_URL}/money-request-list"

def test_navigate_to_contact_us(setup_browser):
    page = setup_browser
    page.goto(BASE_URL)
    navigation = NavigationPage(page)
    navigation.click_contact_us()
    assert page.url == f"{BASE_URL}/contact"

def test_logout_redirects_to_login(setup_browser):
    page = setup_browser
    page.goto(BASE_URL)
    navigation = NavigationPage(page)
    navigation.click_logout()
    assert page.url == f"{BASE_URL}/login"  # Adjust the URL as per the actual login page URL