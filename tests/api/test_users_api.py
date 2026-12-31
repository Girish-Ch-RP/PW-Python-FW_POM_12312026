import pytest


@pytest.mark.api
@pytest.mark.smoke
def test_get_user(user_api):
    response = user_api.get_user(1)

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["id"] == 1
    assert response_data["name"]

@pytest.mark.api
def test_get_all_users(user_api):

    response = user_api.get_all_users()

    assert response.status_code == 200

    response_data = response.json()

    assert isinstance(response_data, list)
    assert len(response_data) > 0


@pytest.mark.api
def test_create_user(user_api):

    payload = {
        "name": "Girish",
        "username": "girish123",
        "email": "girish@example.com"
    }

    response = user_api.create_user(payload)

    # assert response.status_code == 200

    response_data = response.json()

    print(response_data)

    assert response_data["name"] == payload["name"]
    assert response_data["username"] == payload["username"]
