import re
import pytest
from playwright.sync_api import expect
from conftest import fill_owner_form


@pytest.mark.owners
def test_add_owner_form_fields_are_visible(app_page, base_url):
    app_page.goto(f"{base_url}/owners/add")
    app_page.wait_for_load_state("networkidle")

    expect(app_page.locator("#firstName")).to_be_visible()
    expect(app_page.locator("#lastName")).to_be_visible()
    expect(app_page.locator("#address")).to_be_visible()
    expect(app_page.locator("#city")).to_be_visible()
    expect(app_page.locator("#telephone")).to_be_visible()


@pytest.mark.owners
def test_create_owner_successfully(app_page, base_url):
    first_name = "Playwright"
    last_name = "Tester"

    app_page.goto(f"{base_url}/owners/add")
    app_page.wait_for_load_state("networkidle")

    fill_owner_form(app_page, first_name, last_name)

    add_button = app_page.get_by_role("button", name=re.compile("Add Owner|Add|Submit", re.IGNORECASE))
    expect(add_button).to_be_enabled()
    add_button.click()
    app_page.wait_for_load_state("networkidle")

    expect(app_page.get_by_text(first_name, exact=False).first).to_be_visible()
    expect(app_page.get_by_text(last_name, exact=False).first).to_be_visible()


@pytest.mark.owners
def test_find_owner_search_page_loads(app_page, base_url):
    app_page.goto(f"{base_url}/owners")
    app_page.wait_for_load_state("networkidle")

    expect(app_page.locator("#lastName")).to_be_visible()
    expect(app_page.get_by_role("button", name=re.compile("Find", re.IGNORECASE))).to_be_visible()


@pytest.mark.owners
def test_search_existing_owner_by_last_name(app_page, base_url):
    app_page.goto(f"{base_url}/owners")
    app_page.wait_for_load_state("networkidle")

    app_page.locator("#lastName").fill("Davis")
    app_page.get_by_role("button", name=re.compile("Find", re.IGNORECASE)).click()
    app_page.wait_for_load_state("networkidle")

    expect(app_page.get_by_text("Davis", exact=False).first).to_be_visible()
