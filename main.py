from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from pydantic import BaseModel

DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Item(Base):
    __tablename__ = "items"
    id=Column(Integer, primary_key=True,)
    name= Column(String,)
    email=Column(String)
    message=Column(String)
Base.metadata.create_all(bind=engine)
class ItemCreate(BaseModel):
    name:str
    email:str
    message:str
class ItemOut(ItemCreate):
    id: int
    class Config:
        from_attributes = True
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
app = FastAPI()
@app.get("/")
def read_root():
    return {"ok"}
@app.post("/items/")
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    db_item = Item(name=item.name, email=item.email, message=item.message)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item
