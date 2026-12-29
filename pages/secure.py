import pytest
from playwright.sync_api import sync_playwright,expect
class SecurePage:
    def __init__(self,page):
        self.page = page

    def verify(self):
        expect(self.page).to_have_title('Wrong Title')
        print(self.page.title())

