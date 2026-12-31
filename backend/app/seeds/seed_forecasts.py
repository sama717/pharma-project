from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import engine
from app.models import Category, Forecast

import pandas as pd

wide = pd.read_csv("../data/forecast.csv", parse_dates=["month"])
long = wide.melt(id_vars="month", var_name="atc_code", value_name="quantity")

comparison = pd.read_csv("../data/comparison.csv", index_col="atc_code")

with Session(engine) as session:
    ids = {c.atc_code: c.category_id for c in session.scalars(select(Category))}

    for row in long.itertuples():
        session.merge(Forecast(
            category_id=ids[row.atc_code],
            month=row.month.date(),
            expected_sales=row.quantity,
            method=comparison.loc[row.atc_code, "winner"],
        ))

    session.commit()
    print("Forecasts seeded")

