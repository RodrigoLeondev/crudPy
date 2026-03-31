from fastapi import FastAPI, Depends, HTTPException
from model import connection, model
from sqlalchemy.orm import Session
import schema
import services 

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello, World!"}

@app.get("/users/", response_model=list[schema.User])
def get_all_users(db: Session = Depends(connection.get_db)):
    return services.user.get_user(db)

@app.get("/users/{id}", response_model=schema.User)
def get_user_by_id(id: int, db: Session = Depends(connection.get_db)):
    user = services.user.get_user_by_id(db, id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/users/", response_model=schema.User)
def create_user(user: schema.UserCreate, db: Session = Depends(connection.get_db)):
    return services.user.create_user(db, user)

@app.put("/users/{id}", response_model=schema.User)
def update_user(id: int, user: schema.UserCreate, db: Session = Depends(connection.get_db)):
    updated_user = services.user.update_user(db, id, user)
    if updated_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return updated_user

@app.delete("/users/{id}", response_model=schema.User)
def delete_user(id: int, db: Session = Depends(connection.get_db)):
    deleted_user = services.user.delete_user(db, id)
    if deleted_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return deleted_user