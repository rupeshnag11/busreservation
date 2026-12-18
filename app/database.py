import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker 
from app.base import Base

load_dotenv()

database_url = os.getenv("DATABASE_URL")
engine = create_engine(database_url) #Creates the SQLAlchemy engine to communicate with PostgreSQL.
session = sessionmaker(autocommit=False, autoflush=False, bind=engine) #Creates a factory for database sessions to perform queries and transactions.
#session = Session() → Creates a session instance to execute queries.
#sessionmaker(bind=engine) → Associates the database engine with a session.

#Creates and manages database sessions
def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

with engine.connect() as connection:
    print("database connected successfully")
