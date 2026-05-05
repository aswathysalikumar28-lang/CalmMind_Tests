from playwright.sync_api import sync_playwright

def test_anxiety():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # Check Anxiety Level page
        page.goto("http://127.0.0.1:5000/test")
        page.wait_for_timeout(2000)
        print("✅ Anxiety page opened!")
        print("URL:", page.url)
        
        # Mental Health Check
        page.goto("http://127.0.0.1:5000/mental")
        page.wait_for_timeout(2000)
        print("✅ Mental Health Check opened!")
        
        # AI Psychologist
        page.goto("http://127.0.0.1:5000/psychologist")
        page.wait_for_timeout(2000)
        print("✅ AI Psychologist opened!")
        
        # Anxiety Resources
        page.goto("http://127.0.0.1:5000/resources")
        page.wait_for_timeout(2000)
        print("✅ Anxiety Resources opened!")
        
        # Mind Analysis
        page.goto("http://127.0.0.1:5000/mind")
        page.wait_for_timeout(2000)
        print("✅ Mind Analysis opened!")
        
        browser.close()
        print("TEST PASSED ✅")

test_anxiety()