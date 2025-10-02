from playwright.sync_api import sync_playwright, Page, expect

def run_verification(page: Page):
    """
    This test verifies that the app renders a simple heading.
    """
    print("Navigating to the page...")
    page.goto("http://localhost:3000")
    print("Page loaded.")

    # 2. Assert: Check for the main heading.
    print("Looking for heading...")
    heading = page.get_by_role("heading", name="Hello, World!")
    expect(heading).to_be_visible()
    print("Heading found.")

    # 4. Screenshot: Capture the final result for visual verification.
    screenshot_path = "jules-scratch/verification/verification.png"
    print(f"Taking screenshot at {screenshot_path}...")
    page.screenshot(path=screenshot_path)
    print("Screenshot taken.")

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            run_verification(page)
        finally:
            browser.close()

if __name__ == "__main__":
    main()