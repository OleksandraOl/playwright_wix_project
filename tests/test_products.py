from playwright.sync_api import expect


def test_product_names_are_visible(home_page):
    expect(home_page.get_by_text("Shoes").first).to_be_visible()
    expect(home_page.get_by_text("Lipstick").first).to_be_visible()
    expect(home_page.get_by_text("Button-Up T-Shirt").first).to_be_visible()
    expect(home_page.get_by_text("Cool watch").first).to_be_visible()


def test_product_prices_are_visible(home_page):
    expect(home_page.get_by_text("$85.00").first).to_be_visible()
    expect(home_page.get_by_text("$20.00").first).to_be_visible()
    expect(home_page.get_by_text("$10.00").first).to_be_visible()
    expect(home_page.get_by_text("$25.00").first).to_be_visible()


def test_out_of_stock_product_is_displayed(home_page):
    expect(home_page.get_by_text("Backpack").first).to_be_visible()
    expect(home_page.get_by_text("Out of stock").first).to_be_visible()


def test_sale_product_is_displayed(home_page):
    expect(home_page.get_by_text("Sale").first).to_be_visible()
    expect(home_page.get_by_text("$95.00").first).to_be_visible()