import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_backend_health(client):
    """Test the healthz endpoint"""
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json == {"message": "Flask API is running"}

def test_get_all_users(client):
    """Test retrieving all users"""
    response = client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json, list)
    assert len(response.json) > 0

def test_get_user_by_id(client):
    """Test retrieving a specific user by ID"""
    response = client.get("/users/?id=1")
    assert response.status_code == 200
    assert response.json["id"] == 1
    assert response.json["name"] == "Alice"

def test_get_user_invalid_id(client):
    """Test retrieving a user with an invalid ID"""
    response = client.get("/users/?id=999")
    assert response.status_code == 404
    assert response.json["error"] == "User not found"

def test_get_user_non_integer_id(client):
    """Test retrieving a user with a non-integer ID"""
    response = client.get("/users/?id=abc")
    assert response.status_code == 400
    assert response.json["error"] == "ID must be an integer"
