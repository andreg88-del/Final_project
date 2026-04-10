import pytest
from config import BASE_URL_API


def test_get_users(api_session):
    response = api_session.get(f"{BASE_URL_API}/users")
    assert response.status_code == 200
    assert len(response.json()) == 10

def test_get_single_user(api_session):
    response = api_session.get(f"{BASE_URL_API}/users/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Leanne Graham"

def test_create_user(api_session):
    payload = {"name": "Andrey", "username": "andrey_qa", "email": "andrey@test.com"}
    response = api_session.post(f"{BASE_URL_API}/users", json=payload)
    assert response.status_code == 201
    assert response.json()["name"] == "Andrey"

@pytest.mark.parametrize("user_id", range(1, 4))
def test_get_users_parametrize(user_id, api_session):
    response = api_session.get(f"{BASE_URL_API}/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["name"]

