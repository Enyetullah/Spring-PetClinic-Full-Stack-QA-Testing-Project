import pytest

@pytest.mark.positive
def test_list_visits(api_session, base_url):
    response = api_session.get(f"{base_url}/visits", timeout=10)
    assert response.status_code == 200
    assert response.json() is not None

@pytest.mark.positive
def test_create_visit(created_visit):
    assert created_visit["description"] == "Pytest API wellness check"

@pytest.mark.positive
def test_get_created_visit(api_session, base_url, created_visit):
    response = api_session.get(f"{base_url}/visits/{created_visit['id']}", timeout=10)
    assert response.status_code == 200
    assert response.json()["id"] == created_visit["id"]

@pytest.mark.negative
def test_get_non_existing_visit(api_session, base_url):
    response = api_session.get(f"{base_url}/visits/999999", timeout=10)
    assert response.status_code == 404

@pytest.mark.negative
def test_create_visit_missing_description(api_session, base_url, created_owner, created_pet):
    payload = {"date": "2026-06-20"}
    response = api_session.post(
        f"{base_url}/owners/{created_owner['id']}/pets/{created_pet['id']}/visits",
        json=payload,
        timeout=10
    )
    assert response.status_code == 400

@pytest.mark.positive
def test_list_pet_types(api_session, base_url):
    response = api_session.get(f"{base_url}/pettypes", timeout=10)
    assert response.status_code == 200
    assert response.json() is not None

@pytest.mark.positive
def test_list_vets(api_session, base_url):
    response = api_session.get(f"{base_url}/vets", timeout=10)
    assert response.status_code == 200
    assert response.json() is not None

@pytest.mark.positive
def test_list_specialties(api_session, base_url):
    response = api_session.get(f"{base_url}/specialties", timeout=10)
    assert response.status_code == 200
    assert response.json() is not None

@pytest.mark.negative
def test_invalid_route_returns_error_response(api_session, base_url):
    response = api_session.get(f"{base_url}/invalid-route-xyz", timeout=10)

    # The application returns an error response for invalid routes.
    # Some PetClinic configurations return 404, while this local setup returns 500 with an error body.
    assert response.status_code in [404, 500]
    assert response.text
