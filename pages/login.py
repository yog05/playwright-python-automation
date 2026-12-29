import pytest
from playwright.sync_api import sync_playwright
from .secure import SecurePage
class LoginPage:
    def __init__(self,page):
        self.page = page
        self.user = page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address")
        self.pwd = page.get_by_role("textbox", name="Password")
        self.btn = page.get_by_role("button", name="Login")




    def login(self,user,pwd):
        self.user.fill(user)
        self.pwd.fill(pwd)
        self.btn.click()
        return SecurePage(self.page)