from sqlmodel import SQLModel, Field
from pydantic import BaseModel

class User(SQLModel, table=True):
    id:str = Field(primary_key=True)
    name:str
    age:int = Field(gt=0)
    password:str

class UserCreate(BaseModel):
    name:str
    password:str
    age:int = Field(gt=0)

class UserResponse(BaseModel):
    id:str = Field(primary_key=True)
    name:str
    age:int = Field(gt=0)
