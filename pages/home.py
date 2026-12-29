import pytest
from playwright.sync_api import sync_playwright
class HomePage:
    def __init__(self,page):
        self.page = page
    def open(self):
        self.page.goto('https://automationexercise.com/')
        self.page.get_by_role("link", name=" Signup / Login").click()
