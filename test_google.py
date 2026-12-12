import re
from playwright.sync_api import Page, expect

def test_google_amazon(page: Page):
    page.goto("https://www.google.com")

    search_box = page.get_by_role("combobox", name="Search")
    search_box.fill("amazon")
    search_box.press("Enter")

    page.get_by_role("link", name=re.compile("Amazon", re.I)).first.click()

    expect(page).to_have_url(re.compile("amazon"))
    page.wait_for_timeout(10000)