from playwright.sync_api import sync_playwright

def test_chatbot():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # Open dashboard
        page.goto("http://127.0.0.1:5000/dashboard")
        page.wait_for_timeout(2000)
        print("✅ Dashboard opened!")
        
        # Click chat bubble button
        page.click("#chat-btn")
        page.wait_for_timeout(2000)
        print("✅ Chatbot opened!")
        
        browser.close()
        print("TEST PASSED ✅")

test_chatbot()