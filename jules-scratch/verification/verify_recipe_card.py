from playwright.sync_api import sync_playwright, Page, expect

def run_verification(page: Page):
    """
    This test verifies that the RecipeCard component is displayed
    on the main page with the sample recipe data.
    """
    print("Navigating to the page...")
    # 1. Arrange: Go to the app's homepage.
    # Nuxt dev server is running on port 3001.
    page.goto("http://localhost:3001")
    print("Page loaded.")

    # 2. Assert: Check for the main heading.
    print("Looking for heading...")
    heading = page.get_by_role("heading", name="My Recipes")
    expect(heading).to_be_visible()
    print("Heading found.")

    # 3. Assert: Check for the recipe card and its content.
    print("Looking for recipe card...")
    recipe_title = page.get_by_role("heading", name="Spaghetti Carbonara")
    expect(recipe_title).to_be_visible()
    print("Recipe title found.")

    recipe_description = page.get_by_text("A classic Italian pasta dish.")
    expect(recipe_description).to_be_visible()
    print("Recipe description found.")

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