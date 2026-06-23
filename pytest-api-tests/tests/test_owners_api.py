import pytest

@pytest.mark.positive
def test_list_owners(api_session, base_url):
    response = api_session.get(f"{base_url}/owners", timeout=10)
    assert response.status_code == 200
    assert response.json() is not None

@pytest.mark.positive
def test_get_owner_by_id(api_session, base_url):
    response = api_session.get(f"{base_url}/owners/1", timeout=10)
    assert response.status_code == 200
    assert response.json()["id"] == 1

@pytest.mark.positive
def test_create_owner(created_owner):
    assert created_owner["firstName"].startswith("Pytest")
    assert created_owner["telephone"] == "6601234567"

@pytest.mark.positive
def test_update_owner(api_session, base_url, created_owner):
    owner_id = created_owner["id"]
    payload = {
        "id": owner_id,
        "firstName": created_owner["firstName"],
        "lastName": created_owner["lastName"],
        "address": "123 Pytest Street",
        "city": "Kirksville Updated",
        "telephone": "6601234567"
    }
    response = api_session.put(f"{base_url}/owners/{owner_id}", json=payload, timeout=10)
    assert response.status_code in [200, 204]
    response = api_session.get(f"{base_url}/owners/{owner_id}", timeout=10)
    assert response.status_code == 200
    assert response.json()["city"] == "Kirksville Updated"

@pytest.mark.negative
def test_get_non_existing_owner(api_session, base_url):
    response = api_session.get(f"{base_url}/owners/999999", timeout=10)
    assert response.status_code == 404

@pytest.mark.negative
def test_create_owner_missing_first_name(api_session, base_url):
    payload = {
        "lastName": "MissingFirst",
        "address": "123 Pytest Street",
        "city": "Kirksville",
        "telephone": "6601234567"
    }
    response = api_session.post(f"{base_url}/owners", json=payload, timeout=10)
    assert response.status_code == 400

@pytest.mark.negative
def test_create_owner_invalid_telephone(api_session, base_url):
    payload = {
        "firstName": "Invalid",
        "lastName": "Phone",
        "address": "123 Pytest Street",
        "city": "Kirksville",
        "telephone": "abcdef"
    }
    response = api_session.post(f"{base_url}/owners", json=payload, timeout=10)
    assert response.status_code == 400
