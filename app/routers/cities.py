from fastapi import APIRouter, HTTPException, Query
from typing import Optional
import json

router = APIRouter()

def load_cities_data():
    try:
        with open("data/cities.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Cities data file not found")

@router.get("/cities")
async def get_cities(
    province: Optional[str] = Query(None, description="Filter by province code"),
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(50, ge=1, le=100, description="Items per page")
):
    """Get all cities/municipalities, optionally filtered by province with pagination"""
    try:
        cities_data = load_cities_data()
        
        if province:
            filtered_cities = [c for c in cities_data if c["province_code"] == province.upper()]
        else:
            filtered_cities = cities_data
        
        # Pagination
        start_idx = (page - 1) * limit
        end_idx = start_idx + limit
        paginated_cities = filtered_cities[start_idx:end_idx]
        
        return {
            "success": True,
            "message": "Cities retrieved successfully",
            "data": paginated_cities,
            "pagination": {
                "page": page,
                "limit": limit,
                "total_items": len(filtered_cities),
                "total_pages": (len(filtered_cities) + limit - 1) // limit
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/cities/{city_code}")
async def get_city_by_code(city_code: str):
    """Get specific city by code"""
    try:
        cities_data = load_cities_data()
        city = next((c for c in cities_data if c["code"] == city_code.upper()), None)
        
        if not city:
            raise HTTPException(status_code=404, detail="City not found")
            
        return {
            "success": True,
            "message": "City retrieved successfully",
            "data": city
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))