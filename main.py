from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

# ------------------ Models ------------------

# Model for input when creating or updating a todo (user does NOT provide ID)
class TodoCreate(BaseModel):
    title: str            # The title of the todo
    completed: bool = False  # Default status is not completed

# Model for a complete Todo object (includes ID)
class Todo(TodoCreate):
    id: int               # Unique identifier for the todo

# ------------------ Storage ------------------

# In-memory list to store all todos
todos: List[Todo] = []

# Global variable to auto-generate unique IDs for todos
current_id = 1

# ------------------ App Initialization ------------------

app = FastAPI()  # Create FastAPI app instance

# ------------------ Routes ------------------

# Home route to check if API is running
@app.get("/")
def home():
    return {"message": "Todo API is running"}

# ------------------ Create a Todo ------------------
@app.post("/todos")
def create(todo: TodoCreate):
    global current_id  # Use global ID counter

    # Create a new Todo with a unique ID
    new_todo = Todo(
        id=current_id,
        title=todo.title,
        completed=todo.completed
    )

    todos.append(new_todo)  # Add new todo to the list
    current_id += 1          # Increment ID for next todo
    return new_todo          # Return the created todo


# ------------------ Get All Todos ------------------
@app.get("/todos")
def get_all_todos():
    return todos

# ------------------ Get a Single Todo ------------------
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    # Raise 404 error if todo not found
    raise HTTPException(status_code=404, detail="Todo not found")

# ------------------ Update a Todo ------------------
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: TodoCreate):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            # Replace old todo with updated data, keep same ID
            todos[index] = Todo(
                id=todo_id,
                title=updated_todo.title,
                completed=updated_todo.completed
            )
            return todos[index]  # Return updated todo
    # Raise 404 error if todo not found
    raise HTTPException(status_code=404, detail="Todo not found")

# ------------------ Delete a Todo ------------------
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):  
    for todo in todos:
        if todo.id == todo_id:
            todos.remove(todo)   # Remove todo from the list
            return {"message": "Todo deleted"}
    # Raise 404 error if todo not found
    raise HTTPException(status_code=404, detail="Todo not found")
