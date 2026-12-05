def test_create_and_join_room(logged_in):
    created = logged_in.post("/api/rooms").get_json()
    assert len(created["code"]) == 5
    joined = logged_in.post("/api/rooms/join", json={"code": created["code"].lower()})
    assert joined.status_code == 200
    assert logged_in.get(created["url"]).status_code == 200


def test_join_unknown_room(logged_in):
    assert logged_in.post("/api/rooms/join", json={"code": "ZZZZZ"}).status_code == 404
