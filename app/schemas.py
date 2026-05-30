from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional
from pydantic.types import conint

# we need to validate that the data matches what 
# the backend is designed to receive and process
# we can do that by defining the data name and type 
# the code below does the defining and naming

class PostBase(BaseModel):
    title: str         
    content: str       
    published : bool = True

class CreatePost (PostBase):
    pass

class UserOut(BaseModel):
    id : int
    email : EmailStr
    created_at : datetime
    class Config:
        from_attributes=True

class Response (PostBase):
    id: int
    created_at : datetime
    owner_id : int 
    owner : UserOut

    class Config:
        from_attributes=True
    # by default pydantic expects dictionary as data, so the 
    # "orm_mode=True" bit of code tells pydantic to convert orm 
    # output into a dictionary, by default SQL_ALchemy ORM doesn't 
    # give out dictionary  
class PostOut (BaseModel):
    Post : Response
    votes : int

class UserCreate(BaseModel):
    email: EmailStr
    password : str 


class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token : str
    token_type : str

class TokenData(BaseModel):
    id : Optional[str] = None

class Vote (BaseModel):
    post_id : int
    dir : bool
