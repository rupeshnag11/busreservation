from pydantic import BaseModel, EmailStr
from datetime import date

class UserCreate(BaseModel):
    user_name:str
    phone_no:str
    email_id:EmailStr
    dob:date
    address:str
    password:str

class UserResponse(BaseModel):
    id:int
    user_name:str
    phone_no:str
    email_id:EmailStr
    dob:date
    address:str

class LoginRequest(BaseModel):
    email_id:EmailStr
    password:str

class Token(BaseModel): #oauth
    access_token:str
    token_type:str = "bearer"