from playwright.sync_api import sync_playwright
import pytest
def testj(page):
    page.goto('https://the-internet.herokuapp.com/')
    page.get_by_role("link", name="JavaScript Alerts").click()
    page.on('dialog',lambda dialog:dialog.accept('chala ho bhaiya thalapathy kacheri'))
    #page.get_by_role("button", name="Click for JS Alert").click()
    #page.get_by_role("button", name="Click for JS Confirm").click()
    page.get_by_role("button", name="Click for JS Prompt").click()
    page.pause()
