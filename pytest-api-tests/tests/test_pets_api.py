import pytest

@pytest.mark.positive
def test_list_pets(api_session, base_url):
    response = api_session.get(f"{base_url}/pets", timeout=10)
    assert response.status_code == 200
    assert response.json() is not None

@pytest.mark.positive
def test_get_pet_by_id(api_session, base_url):
    response = api_session.get(f"{base_url}/pets/1", timeout=10)
    assert response.status_code == 200
    assert response.json()["id"] == 1

@pytest.mark.positive
def test_create_pet(created_pet):
    assert created_pet["name"].startswith("PytestPet")

@pytest.mark.positive
def test_update_pet(api_session, base_url, created_owner, created_pet):
    payload = {
        "id": created_pet["id"],
        "name": "PytestPetUpdated",
        "birthDate": "2021-05-10",
        "type": {"id": 1, "name": "cat"}
    }
    response = api_session.put(
        f"{base_url}/owners/{created_owner['id']}/pets/{created_pet['id']}",
        json=payload,
        timeout=10
    )
    assert response.status_code in [200, 204]
    response = api_session.get(f"{base_url}/pets/{created_pet['id']}", timeout=10)
    assert response.status_code == 200
    assert response.json()["name"] == "PytestPetUpdated"

@pytest.mark.negative
def test_get_non_existing_pet(api_session, base_url):
    response = api_session.get(f"{base_url}/pets/999999", timeout=10)
    assert response.status_code == 404

@pytest.mark.negative
def test_create_pet_missing_name(api_session, base_url, created_owner):
    payload = {"birthDate": "2021-05-10", "type": {"id": 1, "name": "cat"}}
    response = api_session.post(f"{base_url}/owners/{created_owner['id']}/pets", json=payload, timeout=10)
    assert response.status_code == 400
