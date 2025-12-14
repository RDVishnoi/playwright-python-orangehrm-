from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.pim_page import PIMPage
from utils.config import BASE_URL, USERNAME, PASSWORD

def test_edit_employee():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login = LoginPage(page)
        login.open(BASE_URL)
        login.login(USERNAME, PASSWORD)

        page.wait_for_url("**/dashboard/**")

        pim = PIMPage(page)
        pim.open_pim()
        pim.search_employee("Rahul")
        pim.click_edit()

        page.fill("input[name='middleName']", "Automation")
        page.click("button:has-text('Save')")

        assert page.is_visible("text=Successfully Updated")

        browser.close()
