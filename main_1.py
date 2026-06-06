from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Khadijah's FastAPI Task 1")

# Bonus: In-memory database to store users
users_db = []

# Pydantic model for Request Body (Endpoint 5)
class UserSchema(BaseModel):
    name: str
    age: int

# 1. Health Check Endpoint
@app.get("/")
def health_check():
    return {"message": "Server is running successfully"}

# 2. About Endpoint
@app.get("/about")
def about():
    return {
        "name": "Khadijah",
        "role": "Python Intern"
    }

# 3. Greeting Endpoint (Path Parameter)
@app.get("/greet/{name}")
def greet(name: str):
    return {"message": f"Hello {name}, welcome to FastAPI!"}

# 4. Calculator Endpoint (Query Parameters)
@app.get("/add")
def add(a: int, b: int):
    return {"result": a + b}

# 5. User Creation Endpoint (POST Request)
@app.post("/users")
def create_user(user: UserSchema):
    user_data = user.model_dump()
    users_db.append(user_data)
    return {
        "message": "User created successfully",
        "user": user_data
    }

# Bonus Endpoint: Get all users
@app.get("/users", response_model=List[UserSchema])
def get_users():
    return users_db