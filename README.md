# FastAPI Production Template 🚀

English | [简体中文](README_CN.md)

A production-ready FastAPI project template with best practices, security configurations, and modern project structure.

## ✨ Features

- **Modern Architecture**: Async web framework based on FastAPI
- **Type Safety**: Full type hints with Pydantic data validation
- **Security Built-in**: JWT authentication, password hashing, CORS configuration
- **Database Integration**: SQLAlchemy ORM + Alembic migrations
- **Logging System**: Structured logging with request tracing
- **Error Handling**: Unified exception handling and error responses
- **Environment Management**: Configuration management based on .env files
- **Testing Framework**: pytest + test coverage
- **Code Quality**: pre-commit hooks, formatting, type checking
- **Container Support**: Docker and Docker Compose configurations

## 🏗️ Project Structure

```
.
├── src/
│   └── app/
│       ├── api/           # API routes
│       │   ├── v1/        # API v1 version
│       │   └── v2/        # API v2 version
│       ├── core/          # Core functionality
│       │   ├── config.py  # Configuration management
│       │   ├── security.py # Security utilities
│       │   ├── middleware.py # Middleware
│       │   ├── logging.py # Logging configuration
│       │   └── exceptions.py # Exception handling
│       ├── db/            # Database
│       │   ├── base.py    # Database base
│       │   └── session.py # Database session
│       ├── models/        # Data models
│       ├── services/      # Business logic
│       ├── deps/          # Dependencies
│       └── main.py        # Application entry point
├── tests/                 # Test files
├── .env.example          # Environment variables example
├── pyproject.toml        # Project configuration
├── init_project.py       # Project initialization script
└── start.sh              # Startup script
```

## 🚀 Quick Start

### Method 1: Using Initialization Script (Recommended)

```bash
# Clone the template
git clone https://github.com/yourusername/py-fast-web-frame.git
cd py-fast-web-frame

# Create a new project
python init_project.py my-awesome-api

# Enter the project directory
cd my-awesome-api

# Start the development server
./start.sh
```

### Method 2: Manual Setup

```bash
# Clone and rename
git clone https://github.com/yourusername/py-fast-web-frame.git my-project
cd my-project

# Install dependencies (using uv)
uv sync

# Copy environment variables file
cp .env.example .env

# Edit .env file to set your configuration
# Especially the SECRET_KEY

# Start the development server
./start.sh
```

## 📦 Dependency Management

This project uses [uv](https://github.com/astral-sh/uv) for dependency management:

```bash
# Install all dependencies
uv sync

# Add new dependency
uv add package-name

# Install development dependencies
uv sync --dev
```

## 🔧 Configuration

All configuration is managed through environment variables, see `.env.example`:

```env
# Application configuration
APP_NAME=FastAPI Template
DEBUG=True
ENVIRONMENT=development

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/dbname

# Security
SECRET_KEY=your-secret-key-here
CORS_ORIGINS=["http://localhost:3000"]

# Logging
LOG_LEVEL=INFO
```

## 🗄️ Database

### Using SQLite (Development)
```env
DATABASE_URL=sqlite:///./app.db
```

### Using PostgreSQL (Production)
```env
DATABASE_URL=postgresql://user:password@localhost:5432/dbname
```

### Database Migrations

```bash
# Create migration
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=app tests/

# Run specific test
pytest tests/test_health.py
```

## 🛠️ Development Tools

### Code Formatting
```bash
# Format code
black src tests

# Sort imports
isort src tests
```

### Code Linting
```bash
# Type checking
mypy src

# Code style checking
flake8 src tests
```

### Pre-commit
```bash
# Install pre-commit hooks
pre-commit install

# Run all hooks manually
pre-commit run --all-files
```

## 📚 API Documentation

After starting the server, visit the following addresses to view API documentation:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🔒 Security Best Practices

1. **Never** commit `.env` files to version control
2. Use strong passwords and secure SECRET_KEY in production
3. Configure appropriate CORS origins
4. Use HTTPS (at reverse proxy level)
5. Implement rate limiting
6. Keep dependencies updated

## 🚢 Deployment

### Docker

```bash
# Build image
docker build -t my-api .

# Run container
docker run -p 8000:8000 --env-file .env my-api
```

### Docker Compose

```bash
# Start all services
docker-compose up

# Run in background
docker-compose up -d
```

## 📝 License

MIT License

## 🤝 Contributing

Pull Requests are welcome! Please ensure:

1. Code passes all tests
2. Add necessary tests
3. Update relevant documentation
4. Follow project code style

## 💡 Tips

- Use `loguru` for logging, it's more powerful than standard logging
- All business logic should be placed in the `services/` directory
- Use dependency injection to manage database sessions and other resources
- Write tests for all endpoints
- Use Pydantic models for data validation