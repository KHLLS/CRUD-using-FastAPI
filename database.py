from sqlmodel import create_engine, Session, SQLModel
from typing import Annotated
from fastapi import Depends

sqlite_url = "sqlite:///user.db"
engine = create_engine(
    sqlite_url,
    connect_args={"check_same_thread": False}
)

def create_database_and_column():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDB = Annotated[Session, Depends(get_session)]