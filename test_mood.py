from playwright.sync_api import sync_playwright

def test_mood():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # Mood Tracker
        page.goto("http://127.0.0.1:5000/mood")
        page.wait_for_timeout(2000)
        print("✅ Mood Tracker opened!")
        print("URL:", page.url)
        
        # Self Care Tips
        page.goto("http://127.0.0.1:5000/selfcare")
        page.wait_for_timeout(2000)
        print("✅ Self-Care Tips opened!")
        
        # About
        page.goto("http://127.0.0.1:5000/about")
        page.wait_for_timeout(2000)
        print("✅ About page opened!")
        
        # Contact
        page.goto("http://127.0.0.1:5000/contact")
        page.wait_for_timeout(2000)
        print("✅ Contact page opened!")
        
        browser.close()
        print("TEST PASSED ✅")

test_mood()