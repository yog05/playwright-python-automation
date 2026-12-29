from pathlib import Path
from playwright.sync_api import expect

def testsetif(page):
    page.goto('https://the-internet.herokuapp.com/')
    page.get_by_role("link", name="File Upload").click()
    file_path = Path(r'C:\Users\Admin\Music\practice.txt')
    page.locator("input[type='file']").nth(0).set_input_files(str(file_path))
    page.get_by_role('button', name="Upload").click()
    uploaded_file = page.locator('#uploaded-files')
    assert uploaded_file.inner_text() == 'practice.txt'
    print("Success")

