# FastAPI  

A modern, high-performance Employee Management System API built with FastAPI, SQLAlchemy, and PostgreSQL. This platform provides robust employee data management with advanced filtering, pagination, and rate limiting capabilities.

## 🚀 Features

- **RESTful API**: Built with FastAPI for high performance and automatic API documentation
- **Async/Await**: Fully asynchronous database operations using SQLAlchemy 2.0+ with asyncpg
- **Advanced Filtering**: Filter employees by organization, status, location, company, department, and position
- **Pagination**: Built-in pagination support with customizable page size
- **Rate Limiting**: API rate limiting to prevent abuse
- **Database Migration**: (Ready for Alembic integration)
- **Docker Support**: Complete Docker and Docker Compose setup for easy deployment
- **Comprehensive Testing**: Unit tests with pytest and pytest-asyncio
- **CORS Enabled**: Configured for cross-origin resource sharing
- **Type Safety**: Full type hints and Pydantic validation

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Database Setup](#database-setup)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Docker Deployment](#docker-deployment)
- [Project Architecture](#project-architecture)
- [API Endpoints](#api-endpoints)

## 🔧 Prerequisites

- **Python**: 3.12 or higher
- **PostgreSQL**: 17 or compatible version
- **uv**: Python package installer (recommended)
- **Docker & Docker Compose**: (Optional, for containerized deployment)

## 📁 Project Structure

```
fastapi-uk/
├── app/
│   ├── controller/           # API route controllers
│   │   └── employee_controller.py
│   ├── crud/                 # Database CRUD operations
│   │   └── crud_employee.py
│   ├── models/               # SQLAlchemy models
│   │   ├── employees.py
│   │   └── organizations.py
│   ├── schemas/              # Pydantic schemas
│   │   ├── base.py
│   │   └── employee_schema.py
│   ├── service/              # Business logic layer
│   │   └── employee_service.py
│   └── utils/                # Utility functions
│       └── rate_limiter.py
├── core/
│   ├── base_model/           # Base model classes
│   │   └── timestamp_model.py
│   ├── config.py             # Application configuration
│   ├── db/                   # Database utilities
│   │   ├── create_session.py
│   │   ├── session.py
│   │   └── transactional.py
│   ├── enum/                 # Enumerations
│   │   ├── propagation.py
│   │   └── role.py
│   └── middlewares/          # Custom middlewares
├── test/                     # Test suite
│   ├── conftest.py
│   ├── test_employee_controller.py
│   └── README.md
├── data.sql                  # Database schema
├── index.sql                 # Database indexes
├── docker-compose.yml        # Docker Compose configuration
├── docker-compose.dev.yml    # Development Docker configuration
├── Dockerfile                # Docker image definition
├── pyproject.toml            # Project dependencies
├── pytest.ini                # Pytest configuration
├── server.py                 # Application entry point
└── README.md                 # This file
```

## 🛠️ Installation

### Using uv (Recommended)

1. **Install uv package manager**:
```bash
pip install uv
```

2. **Clone the repository**:
```bash
git clone <repository-url>
cd fastapi-uk
```

3. **Install dependencies**:
```bash
uv sync
```

4. **Activate virtual environment**:
```bash
source .venv/bin/activate
```

5. **Install development dependencies** (optional):
```bash
uv sync --extra dev
```



## ⚙️ Configuration

1. **Create environment file**:
```bash
cp .env.example .env
```

2. **Configure environment variables** in `.env`:
```env
# Application Environment
ENV=development                    # Options: development, production

# Database Configuration
DB_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/uk-learning

# Redis Configuration (for rate limiting)
REDIS_HOST=localhost
REDIS_PORT=6379

# Server Configuration
API_PORT=8000
```

### Configuration Options

| Variable | Description | Default |
|----------|-------------|---------|
| `ENV` | Environment mode (development/production) | `development` |
| `DB_URL` | PostgreSQL connection string | Required |
| `REDIS_HOST` | Redis server host | `localhost` |
| `REDIS_PORT` | Redis server port | `6379` |
| `API_PORT` | API server port | `8000` |
| `DEBUG` | Enable debug mode | `True` |
| `JWT_SECRET_KEY` | JWT secret key | `fastapi` |
| `JWT_ALGORITHM` | JWT algorithm | `HS256` |

## 🗄️ Database Setup

### 1. Create PostgreSQL Database

```bash
# Using psql
psql -U postgres
CREATE DATABASE "uk-learning";
\q
```

### 2. Run Database Schema

```bash
# Create tables
psql -U postgres -d uk-learning -f data.sql

# Create indexes (optional, for performance)
psql -U postgres -d uk-learning -f index.sql
```

### 3. Database Schema Overview

The database consists of two main tables:

#### Organizations Table
- `id`: Primary key
- `name`: Organization name
- `code`: Unique organization code
- `column_config`: JSON configuration for custom columns
- `created_at`, `updated_at`: Timestamps

#### Employees Table
- `id`: Primary key
- `organization_id`: Foreign key to organizations
- `first_name`, `last_name`: Employee names
- `email`: Unique email address
- `phone`: Contact number
- `department`, `location`, `company`, `position`: Employee details
- `status`: Employment status (ACTIVE, NOT_STARTED, TERMINATED)
- `created_at`, `updated_at`: Timestamps


```

## 🚀 Running the Application

### Development Mode

```bash
# Using FastAPI CLI (recommended for development)
fastapi dev server.py

# Using uvicorn directly
uvicorn server:app --reload --host 0.0.0.0 --port 8000

# With custom port
fastapi dev server.py --port 8080
```

The application will be available at:
- **API**: http://localhost:8000
- **Interactive API Docs (Swagger)**: http://localhost:8000/docs
- **Alternative API Docs (ReDoc)**: http://localhost:8000/redoc

### Production Mode

```bash
# Set environment to production
export ENV=production

# Run with multiple workers
uvicorn server:app --host 0.0.0.0 --port 8000 --workers 4
```

## 📚 API Documentation

### Interactive Documentation

Once the server is running, access the auto-generated API documentation:

- **Swagger UI**: http://localhost:8000/docs
  - Interactive API testing interface
  - Try out endpoints directly from the browser
  
- **ReDoc**: http://localhost:8000/redoc
  - Clean, readable API documentation
  - Better for sharing with stakeholders

*Note: In production mode, API documentation is disabled for security.*

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest test/test_employee_controller.py

# Run specific test class
pytest test/test_employee_controller.py::TestGetAllEmployeesWithFilters

# Run specific test case
pytest test/test_employee_controller.py::TestGetAllEmployeesWithFilters::test_get_employees_success_with_defaults
```

### Coverage Reports

```bash
# Generate HTML coverage report
pytest --cov=app --cov-report=html
# Open htmlcov/index.html in browser

# Generate terminal coverage report
pytest --cov=app --cov-report=term-missing

# Coverage with specific threshold
pytest --cov=app --cov-fail-under=80
```

### Test Structure

The test suite includes:
- ✅ Unit tests for employee endpoints
- ✅ Pagination testing
- ✅ Filter and search testing
- ✅ Rate limiting tests
- ✅ Error handling tests
- ✅ Mock database sessions

For detailed testing documentation, see [test/README.md](test/README.md).

## 🐳 Docker Deployment

### Using Docker Compose (Recommended)

1. **Start all services**:
```bash
docker compose -f docker-compose.yml up -d --build
```

This will start:
- PostgreSQL database (port 5432)
- FastAPI application (port 8000)

2. **View logs**:
```bash
docker-compose logs -f api
```

3. **Stop services**:
```bash
docker-compose down
```

4. **Stop and remove volumes**:
```bash
docker-compose down -v
```

### Using Docker Compose (Development)

For development with hot-reload:
```bash
docker-compose -f docker-compose.dev.yml up -d
```

### Building Docker Image Manually

```bash
# Build image
docker build -t fastapi-uk:latest .

# Run container
docker run -d \
  -p 8000:8000 \
  --env-file .env \
  --name fastapi-uk-api \
  fastapi-uk:latest
```

### Docker Environment Variables

Configure in `docker-compose.yml` or pass via `--env-file`:

```yaml
environment:
  ENV: production
  DB_URL: postgresql+asyncpg://postgres:postgres@postgresql:5432/uk-learning
  REDIS_HOST: redis
  REDIS_PORT: 6379
```

## 🏗️ Project Architecture

### Layered Architecture

```
┌─────────────────────────────────────┐
│         Controller Layer            │  ← API Routes & Request Handling
│    (employee_controller.py)         │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│          Service Layer              │  ← Business Logic
│    (employee_service.py)            │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│           CRUD Layer                │  ← Database Operations
│      (crud_employee.py)             │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│          Model Layer                │  ← Database Models
│    (employees.py, organizations.py) │
└─────────────────────────────────────┘
```

### Key Components

1. **Controllers**: Handle HTTP requests and responses
2. **Services**: Business logic and orchestration
3. **CRUD**: Database operations using SQLAlchemy
4. **Models**: SQLAlchemy ORM models
5. **Schemas**: Pydantic models for validation and serialization
6. **Utils**: Helper functions (rate limiting, etc.)
7. **Core**: Configuration, database setup, enums, and shared utilities

## 🔌 API Endpoints

### Health Check

```http
GET /
```

Response:
```json
{
  "message": "Hello World"
}
```

### Get All Employees

```http
GET /employees/?organization_id={id}&status={status}&page={page}&limit={limit}
```

#### Query Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `organization_id` | integer | Yes | - | Organization ID to filter employees |
| `status` | string | No | `ACTIVE` | Employee status: ACTIVE, NOT_STARTED, TERMINATED |
| `location` | string | No | - | Filter by location |
| `company` | string | No | - | Filter by company |
| `department` | string | No | - | Filter by department |
| `position` | string | No | - | Filter by position |
| `page` | integer | No | `1` | Page number for pagination |
| `limit` | integer | No | `10` | Number of items per page |

#### Example Request

```bash
curl -X GET "http://localhost:8000/employees/?organization_id=1&status=ACTIVE&page=1&limit=10"
```

#### Example Response

```json
{
  "data": [
    {
      "id": 1,
      "first_name": "John",
      "last_name": "Doe",
      "email": "john.doe@example.com",
      "phone": "+1234567890",
      "department": "Engineering",
      "location": "London",
      "company": "UK eLearning",
      "position": "Software Engineer",
      "status": "ACTIVE"
    }
  ],
  "page": 1,
  "limit": 10,
  "total": 1,
  "pages": 1
}
```

#### Response Codes

| Code | Description |
|------|-------------|
| `200` | Success |
| `422` | Validation Error (missing required parameters) |
| `429` | Too Many Requests (rate limit exceeded) |
| `500` | Internal Server Error |

### Rate Limiting

API requests are rate-limited to prevent abuse. Rate limit information is included in response headers:

- `X-RateLimit-Limit`: Maximum requests allowed
- `X-RateLimit-Remaining`: Remaining requests in current window
- `X-RateLimit-Reset`: Time when the rate limit resets

## 🔐 Security Features

- **Input Validation**: Pydantic schema validation for all inputs
- **SQL Injection Protection**: SQLAlchemy ORM prevents SQL injection
- **CORS Configuration**: Controlled cross-origin access
- **Rate Limiting**: Prevents API abuse
- **Type Safety**: Full type hints prevent runtime errors

## 📈 Performance Considerations

- **Async/Await**: Non-blocking I/O for better concurrency
- **Connection Pooling**: SQLAlchemy connection pool management
- **Database Indexes**: Optimized queries with proper indexing
- **Pagination**: Prevents large data transfers
- **Docker Multi-stage Build**: Smaller, optimized Docker images




## 🐛 Troubleshooting

### Database Connection Issues

```bash
# Check if PostgreSQL is running
sudo systemctl status postgresql

# Test connection
psql -U postgres -d uk-learning -c "SELECT 1"
```

### Port Already in Use

```bash
# Find process using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>
```


### Docker Issues

```bash
# Clean up Docker resources
docker-compose down -v
docker system prune -a

# Rebuild without cache
docker-compose build --no-cache
```


## 🙏 Acknowledgments

- FastAPI framework by Sebastián Ramírez
- SQLAlchemy ORM
- Pydantic validation
- PostgreSQL database
- Python community



---


**Built with ❤️ using FastAPI and Python**
