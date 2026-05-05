from playwright.sync_api import sync_playwright

def test_assessment():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # Open homepage
        page.goto("http://127.0.0.1:5000")
        page.wait_for_timeout(1500)
        print("✅ Homepage opened!")
        
        # Click Start Assessment button
        page.click("text=Start Assessment")
        page.wait_for_timeout(2000)
        print("✅ Start Assessment clicked!")
        print("URL:", page.url)
        
        browser.close()
        print("TEST PASSED ✅")

test_assessment()