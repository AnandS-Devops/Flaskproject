from app import app

def test_multiply():
    client = app.test_client()
    res = client.get("/multiply/3/4")

    assert res.status_code == 200
    assert res.get_json()["result"] == 12

def test_home():
    client = app.test_client()
    res = client.get("/")

    assert res.status_code == 200
    assert b"DevOps Shopping Store" in res.data

def test_health():
    client = app.test_client()
    res = client.get("/health")

    assert res.status_code == 200
    assert res.get_json()["status"] == "healthy"