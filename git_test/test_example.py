# brancH practice teST
from playwright.sync_api import sync_playwright


def test_example_page_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://example.com")

        # 페이지 타이틀 검증
        assert page.title() == "Example Domain"

        browser.close()
