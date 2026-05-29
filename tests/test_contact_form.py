from playwright.sync_api import expect


def test_contact_form_fields_are_visible(home_page):
    expect(home_page.get_by_text("Name").first).to_be_visible()
    expect(home_page.get_by_text("Address").first).to_be_visible()
    expect(home_page.get_by_text("Email").first).to_be_visible()
    expect(home_page.get_by_text("Phone").first).to_be_visible()
    expect(home_page.get_by_text("Subject").first).to_be_visible()
    expect(home_page.get_by_text("Message").first).to_be_visible()


def test_contact_form_submit_button_is_visible(home_page):
    expect(home_page.get_by_text("Submit").first).to_be_visible()