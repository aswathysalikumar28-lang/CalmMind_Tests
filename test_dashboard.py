from playwright.sync_api import sync_playwright

def test_dashboard():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # Open CalmMind dashboard
        page.goto("http://127.0.0.1:5000/dashboard")
        print("✅ Dashboard opened!")
        
        # Check title
        assert page.is_visible("text=Welcome to CalmMind Dashboard")
        print("✅ Dashboard title visible!")
        
        # Check sidebar items
        assert page.is_visible("text=Mood Tracker")
        print("✅ Mood Tracker visible!")
        
        assert page.is_visible("text=Stress Management")
        print("✅ Stress Management visible!")
        
        assert page.is_visible("text=Mindfulness")
        print("✅ Mindfulness visible!")
        
        assert page.is_visible("text=AI Assistant")
        print("✅ AI Assistant visible!")
        
        page.wait_for_timeout(2000)
        browser.close()
        print("TEST PASSED ✅")

test_dashboard()