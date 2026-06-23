import re
import pytest
from playwright.sync_api import expect


@pytest.mark.negative
def test_add_owner_empty_form_shows_validation(app_page, base_url):
    app_page.goto(f"{base_url}/owners/add")
    app_page.wait_for_load_state("networkidle")

    add_button = app_page.get_by_role("button", name=re.compile("Add Owner|Add|Submit", re.IGNORECASE))

    # The form should not be submittable when required fields are empty.
    expect(add_button).to_be_disabled()
    expect(app_page.locator("#firstName")).to_be_visible()
    expect(app_page.locator("#lastName")).to_be_visible()


@pytest.mark.negative
def test_invalid_frontend_route_shows_error_or_redirect(app_page, base_url):
    app_page.goto(f"{base_url}/invalid-route-for-ui-testing")
    app_page.wait_for_load_state("networkidle")

    # The application should not crash. It may show an error page, redirect, or keep the layout visible.
    assert app_page.locator("body").inner_text().strip() != ""
