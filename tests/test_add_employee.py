from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.pim_page import PIMPage
from utils.config import BASE_URL, USERNAME, PASSWORD

def test_add_employee():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        # Login
        login = LoginPage(page)
        login.open(BASE_URL)
        login.login(USERNAME, PASSWORD)

        page.wait_for_url("**/dashboard/**")

        # PIM Actions
        pim = PIMPage(page)
        pim.open_pim()
        pim.click_add_employee()

        page.fill("input[name='firstName']", "Rahul")
        page.fill("input[name='lastName']", "Tester")
        page.click("button:has-text('Save')")

        page.wait_for_selector("text=Personal Details")
        assert page.is_visible("text=Personal Details")

        browser.close()
