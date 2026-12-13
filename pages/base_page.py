from playwright.sync_api import Page


class BasePage:
    
    # PATH = ""
    
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url
        
    def open(self):
        # self.page.goto(self.base_url + self.PATH)
        self.page.goto(self.base_url)
