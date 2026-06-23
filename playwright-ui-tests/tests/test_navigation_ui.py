import re
import pytest
from playwright.sync_api import expect
from conftest import go_to_home


@pytest.mark.smoke
@pytest.mark.navigation
def test_homepage_loads(app_page, base_url):
    go_to_home(app_page, base_url)

    expect(app_page).to_have_title(re.compile("Pet|Clinic", re.IGNORECASE))


@pytest.mark.navigation
def test_owners_navigation_opens_find_owners_page(app_page, base_url):
    go_to_home(app_page, base_url)

    app_page.get_by_text("Owners", exact=False).first.click()
    app_page.get_by_text("Search", exact=False).first.click()
    app_page.wait_for_load_state("networkidle")

    expect(app_page.locator("#lastName")).to_be_visible()
    expect(app_page.get_by_role("button", name=re.compile("Find", re.IGNORECASE))).to_be_visible()


@pytest.mark.navigation
def test_add_owner_navigation_opens_add_owner_page(app_page, base_url):
    go_to_home(app_page, base_url)

    app_page.get_by_text("Owners", exact=False).first.click()
    app_page.get_by_text("Add", exact=False).first.click()
    app_page.wait_for_load_state("networkidle")

    expect(app_page.locator("#firstName")).to_be_visible()
    expect(app_page.locator("#lastName")).to_be_visible()


@pytest.mark.navigation
def test_veterinarians_page_loads(app_page, base_url):
    go_to_home(app_page, base_url)

    app_page.get_by_text("Veterinarians", exact=False).first.click()
    app_page.wait_for_load_state("networkidle")

    expect(app_page.get_by_text("Veterinarians", exact=False).first).to_be_visible()
