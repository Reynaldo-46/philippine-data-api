import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_all_regions():
    """Test getting all regions"""
    response = client.get("/api/v1/regions")
    assert response.status_code == 200
    
    data = response.json()
    assert data["success"] == True
    assert "message" in data
    assert "data" in data
    assert isinstance(data["data"], list)
    assert len(data["data"]) > 0
    
    # Check structure of first region
    first_region = data["data"][0]
    assert "code" in first_region
    assert "name" in first_region

def test_get_region_by_code():
    """Test getting specific region by code"""
    response = client.get("/api/v1/regions/NCR")
    assert response.status_code == 200
    
    data = response.json()
    assert data["success"] == True
    assert data["data"]["code"] == "NCR"
    assert data["data"]["name"] == "National Capital Region"

def test_get_region_not_found():
    """Test getting non-existent region"""
    response = client.get("/api/v1/regions/XX")
    assert response.status_code == 404

def test_regions_response_structure():
    """Test that regions response follows expected structure"""
    response = client.get("/api/v1/regions")
    data = response.json()
    
    # Check required fields
    assert "success" in data
    assert "message" in data  
    assert "data" in data
    assert isinstance(data["success"], bool)
    assert isinstance(data["message"], str)
    assert isinstance(data["data"], list)