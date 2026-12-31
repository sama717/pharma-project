from backend.app.db import engine
from backend.app.models import Base

Base.metadata.create_all(engine)
print("Tables created")