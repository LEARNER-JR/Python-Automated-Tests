# page_objects.py
from selenium.webdriver.common.by import By

class NewTicketPage:
    def __init__(self, driver):
        self.driver = driver

    @property
    def link(self):
        return self.driver.find_element(By.CSS_SELECTOR, "a[href='/newticket']")

    def click_link(self):
        self.link.click()

    def get_link_text(self):
        return self.link.text

    def is_link_visible(self):
        return self.link.is_displayed()

    def is_link_accessible(self):
        return self.link.is_enabled()