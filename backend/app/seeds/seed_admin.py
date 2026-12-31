import os

import bcrypt
from sqlalchemy.orm import Session

from app.db import engine
from app.models import User

from app.enums import Role

name = os.environ["ADMIN_NAME"]
email = os.environ["ADMIN_EMAIL"].lower()
password = os.environ["ADMIN_PASSWORD"]

password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

with Session(engine) as session:
    user = User(name=name, email=email, password_hash=password_hash, role=Role.SENIOR)
    session.add(user)
    session.commit()

print("Senior created")