from app import app
def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200

def test_add_task():
    client = app.test_client()
    response = client.post("/api/tasks",json={ "title": "Test Task"})
    assert response.status_code == 201
    assert "Test Task" in response.get_json()

def test_empty_title_is_rejected():
    client = app.test_client()
    response = client.post("/api/tasks", json={"title": ""})
    assert response.status_code == 400
    assert response.get_json()["error"] == "Title is required"

def test_long_title_is_rejected():
    client = app.test_client()
    response = client.post("/api/tasks", json={"title": "a" * 51})
    assert response.status_code == 400
    assert response.get_json()["error"] == "Title must be between 2 and 50 characters"