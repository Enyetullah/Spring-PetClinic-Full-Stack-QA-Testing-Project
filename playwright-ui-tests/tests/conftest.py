import os
import pytest
from playwright.sync_api import Page

BASE_URL = os.getenv("PETCLINIC_UI_BASE_URL", "http://localhost:4200").rstrip("/")


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL


@pytest.fixture()
def app_page(page: Page) -> Page:
    page.set_default_timeout(10000)
    return page


def go_to_home(page: Page, base_url: str) -> None:
    page.goto(base_url)
    page.wait_for_load_state("networkidle")


def fill_owner_form(page: Page, first_name: str, last_name: str) -> None:
    page.locator("#firstName").fill(first_name)
    page.locator("#lastName").fill(last_name)
    page.locator("#address").fill("123 Playwright Street")
    page.locator("#city").fill("Kirksville")
    page.locator("#telephone").fill("6601234567")
