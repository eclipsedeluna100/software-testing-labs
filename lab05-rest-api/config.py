BASE_URL = "https://jsonplaceholder.typicode.com"

USER_ID = 1

GET_EXPECTED_ID = 1
GET_EXPECTED_EMAIL = "Sincere@april.biz"
GET_EXPECTED_NAME = "Leanne Graham"

POST_PAYLOAD = {
    "name": "Иван Тестов",
    "username": "ivan_test",
    "email": "ivan.test@example.com",
    "phone": "1-770-736-8031",
    "website": "example.org",
}

PUT_PAYLOAD = {
    "id": USER_ID,
    "name": "Updated User Name",
    "username": "updated_user",
    "email": "updated@example.com",
    "phone": "555-0100",
    "website": "updated.example.com",
}

PUT_EXPECTED_NAME = "Updated User Name"

REQUEST_TIMEOUT = 15
