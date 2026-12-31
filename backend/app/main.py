from fastapi import FastAPI
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import engine
from app.models import Forecast, Stock

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}
     

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


@app.get("/forecasts")
def get_forecast():
     with Session(engine) as session:
        return session.scalars(select(Forecast)).all()


@app.get("/stocks")
def get_stocks():
    with Session(engine) as session:
        return session.scalars(select(Stock)).all()