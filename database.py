from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker



# Database URL
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:fGKkxBTKALZjDLbFUDKPkWJijAVaykeT@maglev.proxy.rlwy.net:21763/railway"



# Engine 
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Session
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit = False)

# Base
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:

        db.close()
