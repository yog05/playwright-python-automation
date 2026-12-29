import pytest
from pathlib import Path
def testdown(page):
    page.goto('https://the-internet.herokuapp.com/')
    page.get_by_role("link", name="File Download", exact=True).click()
    with page.expect_download() as d:
         page.get_by_role("link", name="asm-upload.txt").click()
         dow = d.value
         dow.save_as(path = r'C:\Users\Admin\Videos\o.txt')
