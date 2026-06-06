# FastAPI Task 1 — Khadijah's Internship Assignment
## What is This Project?
This is my first REST API built with FastAPI. 
FastAPI is a modern Python framework used to build 
APIs quickly and efficiently. In this task I created 
simple endpoints from scratch, ran a local server, 
and tested everything through Swagger UI.

## How to Run the Application

### 1. Install Dependencies
pip install fastapi uvicorn

### 2. Start the Server
uvicorn main:app --reload

### 3. Open in Browser
- API Base URL: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

## Endpoints

### 1. Health Check
GET /
Returns: {"message": "Server is running successfully"}

### 2. About
GET /about
Returns: {"name": "Khadijah", "role": "Python Intern"}

### 3. Greeting
GET /greet/{name}
Example: /greet/Khadijah
Returns: {"message": "Hello Khadijah, welcome to FastAPI!"}

### 4. Calculator
GET /add?a=10&b=20
Returns: {"result": 30}

### 5. Create User
POST /users
Body: {"name": "Khadijah", "age": 20}
Returns: {"message": "User created successfully", "user": {"name": "Khadijah", "age": 20}}

## What I Learned
- How to set up and run a FastAPI server using uvicorn
- How to create API endpoints using GET and POST requests
- How path parameters work (passing values directly in the URL)
- How query parameters work (passing values after ? in the URL)
- How to use Pydantic models to validate incoming data
- How to use the terminal to install packages and run a server
- How to debug common errors like wrong folder path and port conflicts
- How Swagger UI automatically documents all endpoints at /docs

### 6. Get All Users (Bonus)
GET /users
Returns all users created in the current session.
