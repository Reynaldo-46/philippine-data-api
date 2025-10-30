import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_all_provinces():
    """Test getting all provinces"""
    response = client.get("/api/v1/provinces")
    assert response.status_code == 200
    
    data = response.json()
    assert data["success"] == True
    assert "data" in data
    assert isinstance(data["data"], list)
    assert len(data["data"]) > 0
    
    # Check structure of first province
    first_province = data["data"][0]
    assert "code" in first_province
    assert "name" in first_province
    assert "region_code" in first_province
    assert "region_name" in first_province

def test_get_provinces_by_region():
    """Test filtering provinces by region"""
    response = client.get("/api/v1/provinces?region=01")
    assert response.status_code == 200
    
    data = response.json()
    assert data["success"] == True
    
    # All provinces should belong to region 01
    for province in data["data"]:
        assert province["region_code"] == "01"

def test_get_province_by_code():
    """Test getting specific province by code"""
    response = client.get("/api/v1/provinces/0434")
    assert response.status_code == 200
    
    data = response.json()
    assert data["success"] == True
    assert data["data"]["code"] == "0434"
    assert data["data"]["name"] == "Laguna"

def test_province_not_found():
    """Test getting non-existent province"""
    response = client.get("/api/v1/provinces/9999")
    assert response.status_code == 404

def test_provinces_response_structure():
    """Test provinces response structure"""
    response = client.get("/api/v1/provinces")
    data = response.json()
    
    # Check required response structure
    assert "success" in data
    assert "message" in data
    assert "data" in data
    assert isinstance(data["success"], bool)
    assert isinstance(data["message"], str)
    assert isinstance(data["data"], list)