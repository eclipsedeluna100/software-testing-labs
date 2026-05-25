import config


class TestGetUser:
    def test_status_code_is_200(self, api):
        response = api.get_user(config.USER_ID)
        assert response.status_code == 200

    def test_response_is_json_with_user_structure(self, api):
        data = api.get_user(config.USER_ID).json()
        assert isinstance(data, dict)
        for field in ("id", "name", "username", "email", "address", "phone", "website"):
            assert field in data, f"Missing field: {field}"

    def test_user_field_values(self, api):
        data = api.get_user(config.USER_ID).json()
        assert data["id"] == config.GET_EXPECTED_ID
        assert data["email"] == config.GET_EXPECTED_EMAIL
        assert data["name"] == config.GET_EXPECTED_NAME


class TestCreateUser:
    def test_status_code_is_201(self, api):
        response = api.create_user(config.POST_PAYLOAD)
        assert response.status_code == 201

    def test_response_contains_sent_fields_and_id(self, api):
        data = api.create_user(config.POST_PAYLOAD).json()
        assert data["name"] == config.POST_PAYLOAD["name"]
        assert data["username"] == config.POST_PAYLOAD["username"]
        assert data["email"] == config.POST_PAYLOAD["email"]
        assert "id" in data
        assert isinstance(data["id"], int)


class TestUpdateUser:
    def test_status_code_is_200(self, api):
        response = api.update_user(config.USER_ID, config.PUT_PAYLOAD)
        assert response.status_code == 200

    def test_response_reflects_updated_values(self, api):
        data = api.update_user(config.USER_ID, config.PUT_PAYLOAD).json()
        assert data["id"] == config.USER_ID
        assert data["name"] == config.PUT_EXPECTED_NAME
        assert data["email"] == config.PUT_PAYLOAD["email"]
        assert data["username"] == config.PUT_PAYLOAD["username"]
