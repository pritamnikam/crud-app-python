@echo off
REM Wait for FastAPI app to be ready
ping -n 6 127.0.0.1 >nul

REM Create a user
curl -X POST "http://localhost:8000/users/" -H "Content-Type: application/json" -d "{\"name\": \"Alice\", \"email\": \"alice@example.com\", \"age\": 30, \"phone_number\": \"123-456-7890\"}"
echo.

REM Get all users
curl -X GET "http://localhost:8000/users/"
echo.

REM Get user by ID
curl -X GET "http://localhost:8000/users/1"
echo.

REM Update user
curl -X PUT "http://localhost:8000/users/1" -H "Content-Type: application/json" -d "{\"name\": \"Alice Updated\", \"email\": \"alice.new@example.com\", \"age\": 31, \"phone_number\": \"999-999-9999\"}"
echo.

REM Get user by new email
curl -X GET "http://localhost:8000/users/1"
echo.

REM Delete user
curl -X DELETE "http://localhost:8000/users/1"
echo.

REM Get all users after delete
curl -X GET "http://localhost:8000/users/"
echo.
