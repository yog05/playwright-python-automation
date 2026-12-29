from pathlib import Path
def testud(page):
    page.goto('https://the-internet.herokuapp.com/')
    page.get_by_role("link", name="File Upload").click()

    with page.expect_file_chooser() as fc:
         page.get_by_role('button',name = 'Choose File').click()
         file_chooser = fc.value
         file_chooser.set_files(r'C:\Users\Admin\Videos\o.txt')
         page.get_by_role("button", name="Upload")