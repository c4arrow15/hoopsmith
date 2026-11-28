import os 

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase


load_dotenv()

url = os.environ["DATABASE_URL"]

engine = create_engine(url)


SessionLocal = sessionmaker(bind = engine)


class Base(DeclarativeBase):
    pass

    


