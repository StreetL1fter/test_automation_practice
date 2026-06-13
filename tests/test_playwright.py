import pytest
from playwright.sync_api import sync_playwright

EXPECTED_TITLE = "Fast and reliable end-to-end testing for modern web apps | Playwright"

@pytest.mark.parametrize("browser_type", ["chromium", "firefox"])
def test_playwright_page_title(browser_type):
    with sync_playwright() as p:
        browser = getattr(p, browser_type).launch(headless=True)
        page = browser.new_page()
        page.goto("https://playwright.dev/")
        actual_title = page.title()
        assert actual_title == EXPECTED_TITLE, (
            f"Заголовок страницы на браузере {browser_type} не совпадает! "
            f"Ожидали: '{EXPECTED_TITLE}', но получили: '{actual_title}'"
        )
        browser.close()