from playwright.sync_api import Page, expect
def test_add_task_in_browser(page: Page):
    page.goto("http://localhost:5000/")
    page.get_by_placeholder ("New Task").fill("Playwright Test Task")
    page.get_by_role("button", name="add").click()
    expect(page.locator("#tasks")).to_contain_text("Playwright Test Task")