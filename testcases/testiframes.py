import pytest
from pathlib import Path
def testdown(page):
    page.goto('https://the-internet.herokuapp.com/')
    page.get_by_role("link", name="Frames", exact=True).click()
    page.get_by_role("link", name="iFrame").click()
    frame = page.frame_locator("iframe[title=\"Rich Text Area\"]")
    editor = frame.locator('body#tinymce')
    editor.fill('chale jese hawaein sanan sanan')


