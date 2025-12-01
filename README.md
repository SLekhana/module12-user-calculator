# Module 12: Calculator API with User Authentication

A FastAPI application with user registration/login and calculation CRUD operations.

## Features

- User Registration and Login with JWT authentication
- Password hashing with bcrypt
- Calculation CRUD operations (Create, Read, Update, Delete, List)
- SQLite database
- Automated testing with pytest
- CI/CD pipeline with GitHub Actions
- Docker containerization

## Project Structure
```
.
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── utils.py
│   ├── database/
│   │   ├── __init__.py
│   │   └── connection.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── calculation.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── calculation.py
│   └── routers/
│       ├── __init__.py
│       ├── users.py
│       └── calculations.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_users.py
│   └── test_calculations.py
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── requirements.txt
├── Dockerfile
├── .env
├── .gitignore
└── README.md
```

## Setup Instructions

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd module12-user-calculator
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the application
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### 5. Access API Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Running Tests
```bash
pytest tests/ -v
```

## API Endpoints

### User Endpoints

- `POST /users/register` - Register a new user
- `POST /users/login` - Login and get access token

### Calculation Endpoints

- `GET /calculations` - List all calculations
- `GET /calculations/{id}` - Get a specific calculation
- `POST /calculations` - Create a new calculation
- `PUT /calculations/{id}` - Update a calculation
- `DELETE /calculations/{id}` - Delete a calculation

## Docker

### Build Docker image
```bash
docker build -t calculator-api .
```

### Run Docker container
```bash
docker run -p 8000:8000 calculator-api
```

## CI/CD Pipeline

The GitHub Actions workflow automatically:
1. Runs tests on every push/pull request
2. Builds and pushes Docker image to Docker Hub on successful tests (main branch only)

### Setup GitHub Secrets

Add these secrets to your GitHub repository:
- `DOCKER_USERNAME` - Your Docker Hub username
- `DOCKER_PASSWORD` - Your Docker Hub password/token

## Docker Hub Repository

Your Docker image will be available at:
`https://hub.docker.com/r/<your-username>/calculator-api`

## Testing the API

### Register a user
```bash
curl -X POST "http://localhost:8000/users/register" \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","username":"testuser","password":"testpass123"}'
```

### Login
```bash
curl -X POST "http://localhost:8000/users/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"testpass123"}'
```

### Create a calculation
```bash
curl -X POST "http://localhost:8000/calculations" \
  -H "Content-Type: application/json" \
  -d '{"operation":"add","operand1":5.0,"operand2":3.0}'
```

### Get all calculations
```bash
curl -X GET "http://localhost:8000/calculations"
```

## Environment Variables

Create a `.env` file with:
```
DATABASE_URL=sqlite:///./calculator.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```
# Module 12 Complete
