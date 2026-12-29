from datetime import date, datetime
from sqlalchemy import ForeignKey, String, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    user_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(150), unique=True)
    password_hash: Mapped[str]
    role: Mapped[str] = mapped_column(String(20))
    is_active: Mapped[bool] = mapped_column(default=True)
    last_login: Mapped[datetime | None]


class Category(Base):
    __tablename__ = "dim_category"

    category_id: Mapped[int] = mapped_column(primary_key=True)
    atc_code: Mapped[str] = mapped_column(String(10), unique=True)
    description: Mapped[str]


class Stock(Base):
    __tablename__ = "stock"

    category_id: Mapped[int] = mapped_column(ForeignKey("dim_category.category_id"), primary_key=True)
    current_stock: Mapped[int]
    safety_stock: Mapped[int]
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())


class Forecast(Base):
    __tablename__ = "forecasts"

    category_id: Mapped[int] = mapped_column(ForeignKey("dim_category.category_id"), primary_key=True)
    month: Mapped[date] = mapped_column(primary_key=True)
    expected_sales: Mapped[float]
    method: Mapped[str] = mapped_column(String(20))


class Order(Base):
    __tablename__ = "orders"

    order_id: Mapped[int] = mapped_column(primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("dim_category.category_id"))
    quantity: Mapped[int]
    status: Mapped[str] = mapped_column(String(20), default="pending")
    ordered_by: Mapped[int] = mapped_column(ForeignKey("users.user_id"))
    ordered_at: Mapped[datetime] = mapped_column(server_default=func.now())
    received_at: Mapped[datetime | None]


class Sale(Base):
    __tablename__ = "sales"

    sale_id: Mapped[int] = mapped_column(primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("dim_category.category_id"))
    quantity: Mapped[int]
    sold_by: Mapped[int] = mapped_column(ForeignKey("users.user_id"))
    sold_at: Mapped[datetime] = mapped_column(server_default=func.now())


class Alert(Base):
    __tablename__ = "alerts"

    alert_id: Mapped[int] = mapped_column(primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("dim_category.category_id"))
    stock_at_alert: Mapped[int]
    urgency: Mapped[str] = mapped_column(String(10))
    status: Mapped[str] = mapped_column(String(10), default="open")
    created_by: Mapped[int] = mapped_column(ForeignKey("users.user_id"))
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())