from pages.Base_Page import BasePage
from playwright.sync_api import expect


class DashboardPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.dashboard_heading = page.locator("#site-header")


    def verify_dashboard_loaded(self):
        expect(self.dashboard_heading).to_be_visible()