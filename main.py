from fastapi import FastAPI, status, HTTPException
from typing import List
from contextlib import asynccontextmanager
from database import create_database_and_column, SessionDB
from sqlmodel import select
from models.user import User, UserCreate, UserResponse

@asynccontextmanager
async def lifespan(app:FastAPI):
    create_database_and_column()
    yield

app = FastAPI(lifespan=lifespan)

@app.post("/api/user",response_model=User,status_code=status.HTTP_201_CREATED)
def create_user(id,user:UserCreate,session:SessionDB):
    new_user = User(
        id = id,
        name = user.name,
        password = user.password,
        age = user.age
    )
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

@app.get("/api/user/{id}", response_model=UserResponse)
def find_user(id:str,session:SessionDB):
    user = session.get(User, id)
    if not user:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail=f"User dengan id:{id} tidak ditemukan")
    return user 

@app.get("/api/user",response_model=List[User])
def show_all(session:SessionDB):
    return session.exec(select(User)).all()

@app.put("/api/user/{id}")
def update(user:User,session:SessionDB,id:str):
    user_update = session.get(User, id)
    if not user_update:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail=f"User dengan id:{id} tidak ditemukan")
    updated_data = user_update.sqlmodel_update(user.model_dump(exclude_unset=True))
    session.add(updated_data)
    session.commit()
    session.refresh(updated_data)
    return updated_data

@app.delete("/api/user/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete(id:str,session:SessionDB):
    user = session.get(User,id)
    if not user:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail=f"User dengan id:{id} tidak ditemukan")
    session.delete(user)
    session.commit()
    return None