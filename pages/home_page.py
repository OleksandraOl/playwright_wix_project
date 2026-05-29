from playwright.sync_api import Page, expect


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.welcome_title = page.get_by_role("heading", name="Welcome")
        self.contact_heading = page.get_by_role("heading", name="Contact Us")

    def open(self):
        self.page.goto("https://symonstorozhenko.wixsite.com/website-1")

    def check_home_page_loaded(self):
        expect(self.welcome_title).to_be_visible()

    def go_to_contact_section(self):
        self.page.get_by_text("Contact Us").first.click()

    def fill_contact_form(self, name, address, email, phone, subject, message):
        self.page.get_by_label("Name").fill(name)
        self.page.get_by_label("Address").fill(address)
        self.page.get_by_label("Email").fill(email)
        self.page.get_by_label("Phone").fill(phone)
        self.page.get_by_label("Subject").fill(subject)
        self.page.get_by_label("Message").fill(message)