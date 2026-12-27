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



# Operator schema
class OperatorCreate(BaseModel):
    bus_operator_name:str
    owner_name:str
    phone_no:str
    email_id:EmailStr
    address:str
    password:str


class OperatorLogin(BaseModel):
    email_id:EmailStr
    password:str


# Driver schema
class DriverCreate(BaseModel):
    driver_name:str
    phone_no:str
    license_no:str
    address:str
    license_expiry:date
    password:str


class DriverLogin(BaseModel):
    phone_no:str
    password:str
