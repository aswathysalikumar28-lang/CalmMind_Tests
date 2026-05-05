from playwright.sync_api import sync_playwright

def test_homepage():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # Step 1: Open CalmMind
        page.goto("http://127.0.0.1:5000")
        print("✅ CalmMind opened!")
        
        # Step 2: Check title
        assert page.is_visible("text=CalmMind")
        print("✅ CalmMind title visible!")
        
        # Step 3: Check tagline
        assert page.is_visible("text=Feeling a bit overwhelmed lately?")
        print("✅ Tagline visible!")
        
        # Step 4: Check Start Assessment button
        assert page.is_visible("text=Start Assessment")
        print("✅ Start Assessment button visible!")
        
        # Step 5: Check trust badges
        assert page.is_visible("text=Private and safe to use")
        print("✅ Private and safe visible!")
        
        assert page.is_visible("text=No sign-up required")
        print("✅ No sign-up required visible!")
        
        page.wait_for_timeout(2000)
        browser.close()
        print("TEST PASSED ✅")

test_homepage()