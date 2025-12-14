from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from utils.config import BASE_URL, USERNAME, PASSWORD

def test_login_orangehrm():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        login = LoginPage(page)
        login.open(BASE_URL)
        login.login(USERNAME, PASSWORD)

        page.wait_for_url("**/dashboard/**")
        assert "dashboard" in page.url

        browser.close()
