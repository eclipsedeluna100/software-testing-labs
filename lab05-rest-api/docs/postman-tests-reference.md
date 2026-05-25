# Справочник: тесты Postman (JavaScript)

## GET — Получить пользователя

```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Response is JSON", function () {
    pm.response.to.be.json;
});

pm.test("User has required fields", function () {
    const json = pm.response.json();
    pm.expect(json).to.have.property("id");
    pm.expect(json).to.have.property("name");
    pm.expect(json).to.have.property("email");
});

pm.test("User field values are correct", function () {
    const json = pm.response.json();
    pm.expect(json.id).to.eql(1);
    pm.expect(json.email).to.eql("Sincere@april.biz");
    pm.expect(json.name).to.eql("Leanne Graham");
});
```

## POST — Создать пользователя

```javascript
pm.test("Status code is 201", function () {
    pm.response.to.have.status(201);
});

pm.test("Created user contains sent data", function () {
    const json = pm.response.json();
    pm.expect(json.name).to.eql("Иван Тестов");
    pm.expect(json.username).to.eql("ivan_test");
});

pm.test("Response has generated id", function () {
    pm.expect(pm.response.json().id).to.be.a("number");
});
```

## PUT — Обновить пользователя

```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Updated fields match request", function () {
    const json = pm.response.json();
    pm.expect(json.name).to.eql("Updated User Name");
    pm.expect(json.email).to.eql("updated@example.com");
});
```

## Collection Run — ожидаемый результат

| Запрос | Тестов | Ожидание |
|--------|--------|----------|
| GET | 4 | 4/4 Pass |
| POST | 4 | 4/4 Pass |
| PUT | 3 | 3/3 Pass |
| **Итого** | **11** | **11/11 Pass** |
