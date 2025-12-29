# Todo List API

## About the Project
This project is a simple **Todo List API** built using **FastAPI** and **Pydantic** in Python.  
It allows users to **create, read, update, and delete (CRUD)** todos. Each todo has:
- a unique **ID** assigned automatically by the server  
- a **title** describing the task  
- a **completed** status indicating if the task is done  

Todos are stored **in memory**, meaning all data is reset when the server stops. The API includes **error handling** for operations on non-existent todos.

## Assignment Context
This project was completed as part of a **backend development assignment** for the Class 10 lecture.  
The goal was to:
- Learn basic **FastAPI setup**  
- Define **data models with Pydantic**  
- Implement all **CRUD operations**  
- Test the API using **Swagger UI** (`/docs`)

## Features
- Auto-generated unique IDs for todos  
- Full CRUD support:
  - Create a todo (POST `/todos`)    
  - Get all todos (GET `/todos`)
  - Get a single todo (GET `/todos/{id}`)  
  - Update a todo (PUT `/todos/{id}`)  
  - Delete a todo (DELETE `/todos/{id}`)  
- HTTP error handling for missing todos

## How to Run
Run the server:

```bash
uvicorn main:app --reload

