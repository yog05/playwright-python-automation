from playwright.sync_api import sync_playwright
import pytest
from pages.home import HomePage
from pages.login import LoginPage
from pages.secure import SecurePage

from testdata.data import INVALID
@pytest.mark.parametrize('user,pwd',INVALID)
def testl(page,user,pwd):
    home = HomePage(page)
    home.open()
    login = LoginPage(page)
    secure = login.login(user,pwd)
    secure.verify()
