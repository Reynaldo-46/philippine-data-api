from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
import json

router = APIRouter()

def load_provinces_data():
    try:
        with open("data/provinces.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Provinces data file not found")

@router.get("/provinces")
async def get_provinces(region: Optional[str] = Query(None, description="Filter by region code")):
    """Get all provinces, optionally filtered by region"""
    try:
        provinces_data = load_provinces_data()
        
        if region:
            filtered_provinces = [p for p in provinces_data if p["region_code"] == region.upper()]
            return {
                "success": True,
                "message": f"Provinces in region {region.upper()} retrieved successfully",
                "data": filtered_provinces
            }
        
        return {
            "success": True,
            "message": "All provinces retrieved successfully",
            "data": provinces_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/provinces/{province_code}")
async def get_province_by_code(province_code: str):
    """Get specific province by code"""
    try:
        provinces_data = load_provinces_data()
        province = next((p for p in provinces_data if p["code"] == province_code.upper()), None)
        
        if not province:
            raise HTTPException(status_code=404, detail="Province not found")
            
        return {
            "success": True,
            "message": "Province retrieved successfully",
            "data": province
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))