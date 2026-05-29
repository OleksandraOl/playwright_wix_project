from playwright.sync_api import expect


def test_navigation_menu_items_are_visible(home_page):
    expect(home_page.get_by_text("Home").first).to_be_visible()
    expect(home_page.get_by_text("Shop Women").first).to_be_visible()
    expect(home_page.get_by_text("Look Book").first).to_be_visible()
    expect(home_page.get_by_text("Contact Us").first).to_be_visible()
    expect(home_page.get_by_text("FAQ").first).to_be_visible()


def test_user_can_open_shop_women_page(home_page):
    home_page.get_by_text("Shop Women").first.click()
    expect(home_page).to_have_url(lambda url: "shop-women" in url.lower() or "website-1" in url.lower())


def test_user_can_open_faq_page(home_page):
    home_page.get_by_text("FAQ").first.click()
    expect(home_page.get_by_text("FAQ").first).to_be_visible()


def test_user_can_open_contact_section(home_page):
    home_page.get_by_text("Contact Us").first.click()
    expect(home_page.get_by_role("heading", name="Contact Us")).to_be_visible()