

# Response Model - Pydantic model

from pydantic import BaseModel


class User(BaseModel):
    name: str
    email: str
    password: str

class ShowUser(BaseModel):
    name: str
    email: str

class Login(BaseModel):
    username: str
    password: str

