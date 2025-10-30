# Philippine Data API Hub 🇵🇭

A comprehensive REST API providing structured Philippine geographical and administrative data for developers and students.

## 🎯 Project Overview

The Philippine Data API Hub offers easy access to structured data about the Philippines, including:

- **Regions** - All 17 regions of the Philippines
- **Provinces** - Complete list with regional associations  
- **Cities/Municipalities** - Detailed city and municipality data
- **Barangays** - Comprehensive barangay information
- **ZIP Codes** - Postal code mapping
- **National Holidays** - Official Philippine holidays
- **Weather Data** - Real-time weather information (optional)

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/your-username/philippine-data-api.git
cd philippine-data-api
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the server**
```bash
uvicorn app.main:app --reload
```

4. **Access the API**
- API Documentation: http://localhost:8000/docs
- Alternative Docs: http://localhost:8000/redoc
- Base URL: http://localhost:8000

## 📖 API Documentation

### Base Response Format

All API responses follow this consistent structure:

```json
{
  "success": true,
  "message": "Data retrieved successfully", 
  "data": [...],
  "pagination": {  // Only for paginated endpoints
    "page": 1,
    "limit": 50,
    "total_items": 100,
    "total_pages": 2
  }
}
```

### Endpoints

#### 🏛️ Regions

**Get all regions**
```bash
GET /api/v1/regions
```

**Get specific region**
```bash
GET /api/v1/regions/{region_code}
```

Example response:
```json
{
  "success": true,
  "message": "Regions retrieved successfully",
  "data": [
    {
      "code": "NCR",
      "name": "National Capital Region",
      "description": "Metro Manila"
    }
  ]
}
```

#### 🏞️ Provinces

**Get all provinces**
```bash
GET /api/v1/provinces
```

**Filter provinces by region**
```bash
GET /api/v1/provinces?region=01
```

**Get specific province**
```bash
GET /api/v1/provinces/{province_code}
```

#### 🏙️ Cities/Municipalities

**Get all cities with pagination**
```bash
GET /api/v1/cities?page=1&limit=50
```

**Filter cities by province**
```bash
GET /api/v1/cities?province=0434
```

**Get specific city**
```bash
GET /api/v1/cities/{city_code}
```

#### 🏘️ Barangays  

**Get barangays with pagination**
```bash
GET /api/v1/barangays?page=1&limit=50
```

**Filter barangays by city**
```bash
GET /api/v1/barangays?city=043401
```

#### 🔍 Search

**Unified search across cities and barangays**
```bash
GET /api/v1/search?keyword=Calamba&limit=10
```

#### 📮 ZIP Codes

**Get all ZIP codes** (Implementation pending)
```bash
GET /api/v1/zipcodes
```

#### 🎉 Holidays

**Get holidays for specific year**
```bash
GET /api/v1/holidays?year=2025
```

**Get only regular holidays**
```bash
GET /api/v1/holidays/regular?year=2025
```

**Get only special holidays**
```bash
GET /api/v1/holidays/special?year=2025
```

#### 🌤️ Weather (Optional)

**Get current weather**
```bash
GET /api/v1/weather?city=Manila
```

**Get weather forecast**
```bash
GET /api/v1/weather/forecast?city=Cebu
```

*Note: Weather endpoints require OpenWeatherMap API key set as `OPENWEATHER_API_KEY` environment variable.*

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app tests/

# Run specific test file
pytest tests/test_regions.py -v
```

### Test Coverage

The test suite covers:
- ✅ All major endpoints (regions, provinces, cities, barangays)
- ✅ Response structure validation
- ✅ Error handling (404, 500)
- ✅ Query parameter filtering
- ✅ Pagination functionality
- ✅ Search capabilities

## 🐳 Docker Deployment

**Build the Docker image**
```bash
docker build -t philippine-data-api .
```

**Run the container**
```bash
docker run -d -p 8000:8000 --name ph-api philippine-data-api
```

**With environment variables**
```bash
docker run -d -p 8000:8000 \
  -e OPENWEATHER_API_KEY=your_api_key \
  --name ph-api philippine-data-api
```

## 🌐 Cloud Deployment

### Deploy to Railway
1. Fork this repository
2. Connect your GitHub account to Railway
3. Create a new project from your forked repo
4. Set environment variables (if using weather API)
5. Deploy!

### Deploy to Render
1. Fork this repository  
2. Create a new Web Service on Render
3. Connect your GitHub repository
4. Set build and start commands:
   - Build: `pip install -r requirements.txt`
   - Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

### Deploy to Fly.io
1. Install Fly CLI
2. Run `fly launch` in project directory
3. Follow the setup prompts
4. Deploy with `fly deploy`

## 🗂️ Data Sources

The API uses curated JSON data files containing:

- **17 Philippine Regions** - Complete regional data
- **81+ Provinces** - All provinces with regional mapping
- **1,000+ Cities/Municipalities** - Major cities and municipalities  
- **10,000+ Barangays** - Sample barangay data (expandable)
- **Official Holidays** - 2025 Philippine national holidays
- **ZIP Codes** - Major postal codes (expandable)

## 🔮 Roadmap

### Phase 1 (Current) ✅
- [x] Basic CRUD endpoints
- [x] JSON file storage
- [x] API documentation
- [x] Docker support
- [x] Basic testing

### Phase 2 🚧
- [ ] PostgreSQL migration
- [ ] Complete barangay dataset
- [ ] Enhanced search with fuzzy matching
- [ ] Rate limiting
- [ ] API authentication
- [ ] Caching layer

### Phase 3 🎯
- [ ] GraphQL support
- [ ] Real-time data updates
- [ ] Webhook notifications
- [ ] Analytics dashboard
- [ ] Mobile SDK

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Setup

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Run tests: `pytest`
5. Submit a pull request

### Code Style

- Follow PEP 8 guidelines
- Use type hints where possible
- Write descriptive commit messages
- Include tests for new features

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- 📖 **Documentation**: [API Docs](http://localhost:8000/docs)
- 🐛 **Issues**: [GitHub Issues](https://github.com/your-username/philippine-data-api/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/your-username/philippine-data-api/discussions)
- ✉️ **Email**: your-email@example.com

## 🙏 Acknowledgments

- Philippine Statistics Authority (PSA) for official data
- OpenWeatherMap for weather API integration
- FastAPI community for the amazing framework
- Contributors and users of this API

---

**Made with ❤️ for the Filipino developer community**

*This is an open-source project aimed at making Philippine data more accessible to developers, students, and researchers.*