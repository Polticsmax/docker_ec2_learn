from fastapi import FastAPI
from sqlalchemy import create_engine , text
import os



app = FastAPI()


DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/docker_demo_db")


engine = create_engine(DATABASE_URL)

@app.get("/")
def home():
    return{"message":"Docker + Postgres + FastAPI is running!"}

@app.get("/db-check")
def db_check():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        return {"database":"connected","result":result.scalar()}
    
    
