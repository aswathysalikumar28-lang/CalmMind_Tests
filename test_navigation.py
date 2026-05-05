from playwright.sync_api import sync_playwright

def test_navigation():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        page.goto("http://127.0.0.1:5000/dashboard")
        page.wait_for_timeout(1000)
        print("✅ Dashboard opened!")
        
        # Test each sidebar page
        page.click("text=Check Anxiety Level")
        page.wait_for_timeout(1500)
        print("✅ Check Anxiety Level:", page.url)
        page.go_back()

        page.click("text=Mindfulness")
        page.wait_for_timeout(1500)
        print("✅ Mindfulness:", page.url)
        page.go_back()

        page.click("text=Stress Management")
        page.wait_for_timeout(1500)
        print("✅ Stress Management:", page.url)
        page.go_back()

        page.click("text=Mood Tracker")
        page.wait_for_timeout(1500)
        print("✅ Mood Tracker:", page.url)
        page.go_back()

        page.click("text=Mental Health Check")
        page.wait_for_timeout(1500)
        print("✅ Mental Health Check:", page.url)
        page.go_back()

        page.click("text=AI Psychologist")
        page.wait_for_timeout(1500)
        print("✅ AI Psychologist:", page.url)
        page.go_back()

        page.click("text=Self-Care Tips")
        page.wait_for_timeout(1500)
        print("✅ Self-Care Tips:", page.url)
        
        browser.close()
        print("TEST PASSED ✅")

test_navigation()