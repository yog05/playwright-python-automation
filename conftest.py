import pytest
import os
import re

from pathlib import Path
from playwright.sync_api import sync_playwright

#Project artifacts directories
BASE_DIR = Path(__file__).resolve().parent
ARTIFACTS_DIR = BASE_DIR / 'artifacts'
SCREENSHOT_DIR = ARTIFACTS_DIR/'screenshots'
TRACE_DIR = ARTIFACTS_DIR/'traces'
SCREENSHOT_DIR.mkdir(parents = True,exist_ok = True)
TRACE_DIR.mkdir(parents = True,exist_ok = True)


#Playwright instance session level
@pytest.fixture(scope='session')
def playwright_instance():
    with sync_playwright() as p:
        yield p
#Browser fixture function level
@pytest.fixture(scope='function')
def browser(playwright_instance):
    browser_name = os.getenv('BROWSER','chromium')
    if browser_name not in ('chromium','webkit','firefox'):
        raise ValueError (f'Unsupported browser: {browser_name}')
    browser_type = getattr(playwright_instance,browser_name)
    browser = browser_type.launch(headless=False)
    yield browser
    browser.close()


#single pytest reporting hook
@pytest.hookimpl(hookwrapper = True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f'rep_{report.when}',report)
#page fixture with screenshot and tracing
@pytest.fixture(scope='function')
def page(browser,request):
    context = browser.new_context()
    #start tracing BEFORE creating the page
    context.tracing.start(screenshots=True,snapshots=True,sources=True)
    page = context.new_page()
    yield page
    #check whether test failed
    report = getattr(request.node,'rep_call',None)
    if report and report.failed:
        #sanitize test name to avoid unwanted folders
     filename = re.sub(r'[^ A-Za-z0-9_-]+','_',request.node.nodeid)
        #screenshot path
     screenshot_path = SCREENSHOT_DIR /f'{filename}.png'
     trace_path = TRACE_DIR / f'{filename}.zip'
    #save screenshot
     page.screenshot(path=str(screenshot_path),full_page=False)
     print(f'\n screenshot saved:{screenshot_path}')
     context.tracing.stop(path=str(trace_path))
     print(f'\n Trace saved : {trace_path}')
    else:
        #stop tracing without saving successful test traces
          context.tracing.stop()
          context.close()














