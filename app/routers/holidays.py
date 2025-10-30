from fastapi import APIRouter, HTTPException, Query
from typing import Optional
import json

router = APIRouter()

def load_holidays_data(year: str = "2025"):
    try:
        filename = f"data/holidays_{year}.json"
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Holidays data for year {year} not found")

@router.get("/holidays")
async def get_holidays(year: Optional[int] = Query(2025, description="Year for holidays")):
    """Get Philippine national holidays for a specific year"""
    try:
        holidays_data = load_holidays_data(str(year))
        return {
            "success": True,
            "message": f"Holidays for {year} retrieved successfully",
            "data": holidays_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/holidays/regular")
async def get_regular_holidays(year: Optional[int] = Query(2025, description="Year for holidays")):
    """Get only regular holidays"""
    try:
        holidays_data = load_holidays_data(str(year))
        regular_holidays = [h for h in holidays_data if h["type"] == "regular"]
        return {
            "success": True,
            "message": f"Regular holidays for {year} retrieved successfully",
            "data": regular_holidays
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/holidays/special")
async def get_special_holidays(year: Optional[int] = Query(2025, description="Year for holidays")):
    """Get only special non-working holidays"""
    try:
        holidays_data = load_holidays_data(str(year))
        special_holidays = [h for h in holidays_data if h["type"] == "special"]
        return {
            "success": True,
            "message": f"Special holidays for {year} retrieved successfully",
            "data": special_holidays
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))