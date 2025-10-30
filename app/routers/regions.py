from fastapi import APIRouter, HTTPException
from typing import List
import json
import os

router = APIRouter()

def load_regions_data():
    try:
        with open("data/regions.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Regions data file not found")

@router.get("/regions")
async def get_regions():
    """Get all Philippine regions"""
    try:
        regions_data = load_regions_data()
        return {
            "success": True,
            "message": "Regions retrieved successfully",
            "data": regions_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/regions/{region_code}")
async def get_region_by_code(region_code: str):
    """Get specific region by code"""
    try:
        regions_data = load_regions_data()
        region = next((r for r in regions_data if r["code"] == region_code.upper()), None)
        
        if not region:
            raise HTTPException(status_code=404, detail="Region not found")
            
        return {
            "success": True,
            "message": "Region retrieved successfully",
            "data": region
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))