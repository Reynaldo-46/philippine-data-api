import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_endpoint():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    
    data = response.json()
    assert data["success"] == True
    assert "message" in data
    assert "data" in data
    assert "version" in data["data"]
    assert "endpoints" in data["data"]

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    
    data = response.json()
    assert data["success"] == True
    assert data["data"]["status"] == "ok"

def test_search_functionality():
    """Test search endpoint"""
    response = client.get("/api/v1/search?keyword=Calamba")
    assert response.status_code == 200
    
    data = response.json()
    assert data["success"] == True
    assert "data" in data
    assert isinstance(data["data"], list)

def test_pagination():
    """Test pagination on cities endpoint"""
    response = client.get("/api/v1/cities?page=1&limit=5")
    assert response.status_code == 200
    
    data = response.json()
    assert data["success"] == True
    assert "pagination" in data
    assert data["pagination"]["page"] == 1
    assert data["pagination"]["limit"] == 5