def test_multiply():
    client = app.test_client()
    res = client.get("/multiply/3/4")
    assert res.get_json()["result"] == 12