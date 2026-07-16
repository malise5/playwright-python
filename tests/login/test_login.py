from config.settings import USERNAME, PASSWORD
from pages.login_page import LoginPage


def test_admin_can_login(page, base_url):
    login = LoginPage(page, base_url)

    login.open()

    dashboard = login.login(
        USERNAME,
        PASSWORD
    )

    dashboard.assert_loaded()