# conftest.py
import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(params=["Desktop", "iPhone 13", "iPad Pro 11"])
def browser_page(request):
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)

    if request.param == "Desktop":
        context = browser.new_context(
            viewport={"width": 1280, "height": 800}
        )
    else:
        device = playwright.devices[request.param]
        context = browser.new_context(**device)

    page = context.new_page()
    yield page  

    context.close()
    browser.close()
    playwright.stop()
