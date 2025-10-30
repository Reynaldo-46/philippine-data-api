from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import regions, provinces, cities, barangays, holidays, weather

app = FastAPI(
    title="Philippine Data API Hub",
    description="A comprehensive REST API providing structured Philippine geographical and administrative data",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS configuration for open access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(regions.router, prefix="/api/v1", tags=["Regions"])
app.include_router(provinces.router, prefix="/api/v1", tags=["Provinces"])
app.include_router(cities.router, prefix="/api/v1", tags=["Cities"])
app.include_router(barangays.router, prefix="/api/v1", tags=["Barangays"])
app.include_router(holidays.router, prefix="/api/v1", tags=["Holidays"])
app.include_router(weather.router, prefix="/api/v1", tags=["Weather"])

@app.get("/")
async def root():
    return {
        "success": True,
        "message": "Welcome to Philippine Data API Hub",
        "data": {
            "version": "1.0.0",
            "documentation": "/docs",
            "endpoints": [
                "/api/v1/regions",
                "/api/v1/provinces",
                "/api/v1/cities", 
                "/api/v1/barangays",
                "/api/v1/holidays",
                "/api/v1/weather"
            ]
        }
    }

@app.get("/health")
async def health_check():
    return {
        "success": True,
        "message": "API is healthy",
        "data": {"status": "ok"}
    }