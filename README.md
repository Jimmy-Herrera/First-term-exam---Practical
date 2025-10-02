# CRUD API for Users + Controlled Brute Force Test

## Description
This project implements a REST API developed in **FastAPI** with a **SQLite** database, allowing CRUD operations on users.  
It includes a Bash script to perform a controlled brute force test on the API for analysis and security measurement purposes.

## Project Structure

CRUD_API/
│
├── main.py
├── models.py
├── database.py
├── crud.py
├── requirements.txt
├── brute_force.sh
└── README.md

## Requirements
- Python 3.10+
- Git Bash or compatible terminal
- SQLite
- Bash

## Installation

1. Clone or download the project.
2. Enter the project directory:
"cd C:\Users\Jimmy\go\src\CRUD_API"
3. Create virtual environment:
"python -m venv venv"
4. Activate virtual environment:
".\venv\Scripts\Activate.ps1"
In case of execution restriction in PowerShell:
"Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass"
5. Install dependencies:
"pip install -r requirements.txt"
If the file "requirements.txt" does not exist:
"pip install fastapi uvicorn sqlalchemy pydantic"

## Run the API

With the virtual environment active:
"uvicorn main:app --reload --host 127.0.0.1 --port 8000"

The API will be available at:
"http://127.0.0.1:8000"

Interactive documentation:
"http://127.0.0.1:8000/docs"

## CRUD Endpoints

| Method | Path           | Description                               |
|--------|----------------|-------------------------------------------|
| POST   | /users         | Create user (receives password in plain text) |
| GET    | /users         | List users                               |
| GET    | /users/{id}    | Get specific user                        |
| PUT    | /users/{id}    | Update user (except password)           |
| DELETE | /users/{id}    | Delete user                              |
| POST   | /login         | Authenticate user                        |

## Create Test User

Example:
"curl -X POST "http://127.0.0.1:8000/users" \
-H "Content-Type: application/json" \
-d '{"username":"testuser","password":"Jimmy123"}'"

## Test Login Manually

Example:
"curl -X POST "http://127.0.0.1:8000/login" \
-H "Content-Type: application/json" \
-d '{"username":"testuser","password":"Jimmy123"}'"

Expected response:
{"detail":"Login successful"}

## Brute Force Script ("brute_force.sh")

### Content:
"#!/bin/bash

URL="http://127.0.0.1:8000/login"
USER="testuser"

PASSWORD_LIST=("123" "password" "admin" "test" "1234" "12345" "Jimmy123")

for PASS in "${PASSWORD_LIST[@]}"
do
    echo "Testing password: $PASS"
    RESPONSE=$(curl -s -X POST "$URL" \
        -H "Content-Type: application/json" \
        -d "{\"username\":\"$USER\",\"password\":\"$PASS\"}")
    echo "Response: $RESPONSE"
done"

### Execution permissions:
"chmod +x brute_force.sh"

### Run:
"./brute_force.sh"

## Expected Result
The script will test each password defined in "PASSWORD_LIST" for the specified user.  
When it finds the correct one ("Jimmy123" in this example), it will return:
{"detail":"Login successful"}

### Author
Information Systems Engineer  
Jimmy
