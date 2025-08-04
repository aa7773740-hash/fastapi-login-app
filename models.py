
from sqlalchemy import Column, Integer, String
from database import Base



# Every field which have to be inside table (model)


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)
    password = Column(String)

    
