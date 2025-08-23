from playwright.sync_api import Page

class NavigationPage:
    def __init__(self, page: Page):
        self.page = page

    @property
    def dashboard_link(self):
        return self.page.locator("a[href='/dashboard']")

    @property
    def profile_link(self):
        return self.page.locator("a[href='/profile']")

    @property
    def transactions_link(self):
        return self.page.locator("a[href='/transactions']")

    @property
    def manage_beneficiaries_link(self):
        return self.page.locator("a[href='/manage-beneficiaries']")

    @property
    def money_request_list_link(self):
        return self.page.locator("a[href='/money-request-list']")

    @property
    def contact_us_link(self):
        return self.page.locator("a[href='/contact']")

    @property
    def logout_link(self):
        return self.page.locator("a:has-text('Logout')")

    def click_dashboard(self):
        self.dashboard_link.click()

    def click_profile(self):
        self.profile_link.click()

    def click_transactions(self):
        self.transactions_link.click()

    def click_manage_beneficiaries(self):
        self.manage_beneficiaries_link.click()

    def click_money_request_list(self):
        self.money_request_list_link.click()

    def click_contact_us(self):
        self.contact_us_link.click()

    def click_logout(self):
        self.logout_link.click()