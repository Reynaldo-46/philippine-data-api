from pydantic import BaseModel
from typing import List, Optional, Any

class APIResponse(BaseModel):
    success: bool
    message: str
    data: Any

class Region(BaseModel):
    code: str
    name: str
    description: Optional[str] = None

class Province(BaseModel):
    code: str
    name: str
    region_code: str
    region_name: str

class City(BaseModel):
    code: str
    name: str
    province_code: str
    province_name: str
    classification: str  # city, municipality

class Barangay(BaseModel):
    code: str
    name: str
    city_code: str
    city_name: str

class Holiday(BaseModel):
    date: str
    name: str
    type: str  # regular, special
    description: Optional[str] = None

class ZipCode(BaseModel):
    code: str
    city: str
    province: str
    region: str

class WeatherData(BaseModel):
    city: str
    temperature: float
    humidity: int
    description: str
    pressure: float
    wind_speed: float