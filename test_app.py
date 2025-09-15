import app as myapp

def test_home_returns_200():
    client = myapp.app.test_client()
    resp = client.get("/")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"
    assert "Hello" in data["message"]
