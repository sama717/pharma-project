import pandas as pd
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import engine
from app.models import Category, Stock

STOCK = {
    "M01AB": 100,
    "M01AE": 80,
    "N02BA": 60,
    "N02BE": 300,
    "N05B": 200,
    "N05C": 10,
    "R03": 150,
    "R06": 50,
}

comparison = pd.read_csv("../data/comparison.csv", index_col="atc_code")

with Session(engine) as session:
    for category in session.scalars(select(Category)):
        code = category.atc_code

        row = Stock(
            category_id=category.category_id,
            current_stock=STOCK[code],
            safety_stock=int(comparison.loc[code, "safety"]),
        )

        session.merge(row)

    session.commit()
    print("Stock seeded")