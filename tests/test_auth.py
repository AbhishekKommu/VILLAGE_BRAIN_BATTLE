def test_register_and_login(client):
    r = client.post("/auth/register", data={"username": "sita", "email": "sita@example.com", "password": "secret1"})
    assert r.status_code == 302
    client.get("/auth/logout")
    r = client.post("/auth/login", data={"identifier": "sita", "password": "secret1"})
    assert r.status_code == 302


def test_register_rejects_short_password(client):
    r = client.post("/auth/register", data={"username": "sita", "email": "s@example.com", "password": "123"}, follow_redirects=True)
    assert b"at least 6" in r.data


def test_wrong_password(client):
    client.post("/auth/register", data={"username": "sita", "email": "sita@example.com", "password": "secret1"})
    client.get("/auth/logout")
    r = client.post("/auth/login", data={"identifier": "sita", "password": "nope"}, follow_redirects=True)
    assert b"Wrong username or password" in r.data


def test_lobby_requires_login(client):
    assert client.get("/lobby").status_code == 302
