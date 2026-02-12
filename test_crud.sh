#!/bin/bash
# Wait for FastAPI app to be ready
sleep 5

# Create a user
curl -X POST "http://localhost:8080/users/" -H "Content-Type: application/json" -d '{"name": "Alice", "email": "alice@example.com", "age": 30, "phone_number": "123-456-7890"}'
echo

# Get all users
curl -X GET "http://localhost:8080/users/"
echo

# Get user by ID
curl -X GET "http://localhost:8080/users/1"
echo

# Update user
curl -X PUT "http://localhost:8080/users/1" -H "Content-Type: application/json" -d '{"name": "Alice Updated", "email": "alice.new@example.com", "age": 31, "phone_number": "999-999-9999"}'
echo

# Get user by new email
curl -X GET "http://localhost:8080/users/1"
echo

# Delete user
curl -X DELETE "http://localhost:8080/users/1"
echo

# Get all users after delete
curl -X GET "http://localhost:8080/users/"
echo
