from playwright.sync_api import expect

from pages.base_page import BasePage


class DashboardPage(BasePage):
    # PATH = "/web/index.php/dashboard/index"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)

        self.heading = page.get_by_role("heading", name="Dashboard")

    def assert_loaded(self):
        expect(self.heading).to_be_visible()
