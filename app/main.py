from fastapi import FastAPI
from app.database.connection import engine, Base
from app.routers import users_router, calculations_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Calculator API",
    description="A simple calculator API with user authentication",
    version="1.0.0"
)

# Include routers
app.include_router(users_router)
app.include_router(calculations_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Calculator API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
