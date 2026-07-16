from playwright.sync_api import Page

# from config.settings import LOGIN_URL
from pages.base_page import BasePage
from pages.dashboard_page import DashboardPage

class LoginPage(BasePage):
    
    PATH = "/web/index.php/auth/login"
    
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        # self.username_input = page.locator("input[name='username']")
        self.username_input = page.get_by_role("textbox", name="Username")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Login")

    # def navigate(self):
    #     # self.page.goto(LOGIN_URL)
    #     self.page.goto(self.PATH)

    def login(self, username: str, password: str) -> DashboardPage:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        return DashboardPage(self.page, self.base_url)