import os
import pytest
import requests

BASE_URL = os.getenv("PETCLINIC_BASE_URL", "http://localhost:9966/petclinic/api").rstrip("/")
AUTH_USER = os.getenv("PETCLINIC_AUTH_USER")
AUTH_PASSWORD = os.getenv("PETCLINIC_AUTH_PASSWORD")

@pytest.fixture(scope="session")
def api_session():
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    if AUTH_USER and AUTH_PASSWORD:
        session.auth = (AUTH_USER, AUTH_PASSWORD)
    return session

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture(scope="session", autouse=True)
def verify_api_is_running(api_session, base_url):
    response = api_session.get(f"{base_url}/owners", timeout=10)
    assert response.status_code == 200

@pytest.fixture()
def created_owner(api_session, base_url):
    payload = {
        "firstName": "Pytest",
        "lastName": "Owner",
        "address": "123 Pytest Street",
        "city": "Kirksville",
        "telephone": "6601234567"
    }
    response = api_session.post(f"{base_url}/owners", json=payload, timeout=10)
    assert response.status_code == 201, response.text
    data = response.json()
    assert "id" in data
    return data

@pytest.fixture()
def created_pet(api_session, base_url, created_owner):
    payload = {
        "name": "PytestPet",
        "birthDate": "2021-05-10",
        "type": {"id": 1, "name": "cat"}
    }
    response = api_session.post(f"{base_url}/owners/{created_owner['id']}/pets", json=payload, timeout=10)
    assert response.status_code == 201, response.text
    data = response.json()
    assert "id" in data
    return data

@pytest.fixture()
def created_visit(api_session, base_url, created_owner, created_pet):
    payload = {
        "date": "2026-06-20",
        "description": "Pytest API wellness check"
    }
    response = api_session.post(
        f"{base_url}/owners/{created_owner['id']}/pets/{created_pet['id']}/visits",
        json=payload,
        timeout=10
    )
    assert response.status_code == 201, response.text
    data = response.json()
    assert "id" in data
    return data
