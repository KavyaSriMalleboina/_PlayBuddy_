from sqlalchemy import *
from sqlalchemy.orm import *
from core.config import DB_URL

engine = create_engine(DB_URL)

def get_db():
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()