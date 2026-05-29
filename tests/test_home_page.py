from playwright.sync_api import expect


def test_home_page_loads(home_page):
    expect(home_page).to_have_title("Home | playwright-practice")
    expect(home_page.get_by_role("heading", name="Welcome")).to_be_visible()


def test_main_text_is_visible(home_page):
    expect(home_page.get_by_text("Fashion You’ll Love")).to_be_visible()


def test_about_section_is_visible(home_page):
    expect(home_page.get_by_role("heading", name="About playwright-practice")).to_be_visible()
    expect(home_page.get_by_text("Celebrating Beauty and Style")).to_be_visible()


def test_contact_information_is_visible(home_page):
    expect(home_page.get_by_text("symonstorozhenko@gmail.com")).to_be_visible()
    expect(home_page.get_by_text("123-456-7890")).to_be_visible()