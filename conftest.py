import pytest


BASE_URL = "https://symonstorozhenko.wixsite.com/website-1"


@pytest.fixture
def home_page(page):
    page.goto(BASE_URL)
    return page