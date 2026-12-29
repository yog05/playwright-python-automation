from playwright.sync_api import sync_playwright
import pytest
def testselo(page):
    page.goto('https://the-internet.herokuapp.com/')
    page.get_by_role("link", name="Dropdown", exact=True).click()
    page.locator('#dropdown').select_option('Option 1')
    page.pause()