from passlib.context import CryptContext
from jose import jwt
from datetime import datetime,timedelta,timezone
import os 

from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")

ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

REFRESH_TOKEN_EXPIRE_DAYS = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS"))

pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")



def hashed_password(password):
    return pwd_context.hash(password)

def verify_password(password, hashed_password):
    return pwd_context.verify(password,hashed_password)

def create_access_token(data):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return token


def verify_token(token):        
    payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    return payload


def create_refresh_token(data):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(days=7)
    to_encode.update({"exp":expire})
    token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return token

def verify_refresh_token(token):
    payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    return payload