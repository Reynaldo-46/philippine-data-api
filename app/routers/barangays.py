from fastapi import APIRouter, HTTPException, Query
from typing import Optional
import json

router = APIRouter()

def load_barangays_data():
    try:
        with open("data/barangays.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Barangays data file not found")

@router.get("/barangays")
async def get_barangays(
    city: Optional[str] = Query(None, description="Filter by city code"),
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(50, ge=1, le=100, description="Items per page")
):
    """Get all barangays, optionally filtered by city with pagination"""
    try:
        barangays_data = load_barangays_data()
        
        if city:
            filtered_barangays = [b for b in barangays_data if b["city_code"] == city.upper()]
        else:
            filtered_barangays = barangays_data
        
        # Pagination
        start_idx = (page - 1) * limit
        end_idx = start_idx + limit
        paginated_barangays = filtered_barangays[start_idx:end_idx]
        
        return {
            "success": True,
            "message": "Barangays retrieved successfully",
            "data": paginated_barangays,
            "pagination": {
                "page": page,
                "limit": limit,
                "total_items": len(filtered_barangays),
                "total_pages": (len(filtered_barangays) + limit - 1) // limit
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/search")
async def search_locations(
    keyword: str = Query(..., description="Search keyword for cities or barangays"),
    limit: int = Query(20, ge=1, le=50, description="Maximum results to return")
):
    """Unified search for cities and barangays"""
    try:
        # Load both cities and barangays data
        with open("data/cities.json", "r", encoding="utf-8") as file:
            cities_data = json.load(file)
        with open("data/barangays.json", "r", encoding="utf-8") as file:
            barangays_data = json.load(file)
        
        results = []
        keyword_lower = keyword.lower()
        
        # Search in cities
        for city in cities_data:
            if keyword_lower in city["name"].lower():
                results.append({
                    "type": "city",
                    "code": city["code"],
                    "name": city["name"],
                    "province": city["province_name"],
                    "classification": city["classification"]
                })
        
        # Search in barangays
        for barangay in barangays_data:
            if keyword_lower in barangay["name"].lower():
                results.append({
                    "type": "barangay",
                    "code": barangay["code"],
                    "name": barangay["name"],
                    "city": barangay["city_name"]
                })
        
        # Limit results
        limited_results = results[:limit]
        
        return {
            "success": True,
            "message": f"Search results for '{keyword}'",
            "data": limited_results,
            "total_found": len(results)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))