from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.schema import UserCreate, UserResponse, LoginRequest, Token
from app.auth.utils import hashed_password, verify_password, create_access_token, create_refresh_token, verify_refresh_token
from app.database import get_db
from app import models
from app.auth.jwt import get_current_user
from fastapi.security import OAuth2PasswordRequestForm
from app.auth.utils import verify_password,create_access_token

router = APIRouter(prefix="/auth", tags=["Authentication"])

#user registration
@router.post("/register",response_model=UserResponse)
def register_user(user_data:UserCreate,db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.email_id==user_data.email_id).first()
    if user:
        raise HTTPException(status_code=400,detail="email already exists")
    new_user=models.User(
        user_name=user_data.user_name,
        phone_no=user_data.phone_no,
        email_id=user_data.email_id,
        dob=user_data.dob,
        address=user_data.address,
        password_hash= hashed_password(user_data.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)#fetches the latest database values and updates the Python object.
    result={
        "id":new_user.id,
        "user_name":new_user.user_name,
        "phone_no":new_user.phone_no,
        "email_id":new_user.email_id,
        "dob":new_user.dob,
        "address":new_user.address,
        "message":"registered successfully"
    }
    return result

""""
@router.post("/login")
def login_user(login_data:LoginRequest,db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.email_id==login_data.email_id).first()
    if user is None:
        raise HTTPException(status_code=401,detail="Invalid email or password")
    if not verify_password(login_data.password,user.password_hash):
        raise HTTPException(status_code=401,detail="Invalid email or password")
    access_token=create_access_token({"sub":str(user.id)})
    refresh_token=create_refresh_token({"sub":str(user.id)})
    result={
        "message":"Login successful",
        "user_id":user.id,
        "user_name":user.user_name,
        "access_token":access_token,
        "refresh_token":refresh_token,
        "token_type":"bearer"
    }
    return result
"""
@router.post("/login",response_model=Token)
def login_user(form_data:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.email_id==form_data.username).first()
    if user is None:
        raise HTTPException(status_code=401,detail="Invalid email or password")
    if not verify_password(form_data.password,user.password_hash):
        raise HTTPException(status_code=401,detail="Invalid email or password")
    access_token=create_access_token({"sub":str(user.id)})
    return {
        "access_token":access_token,
        "token_type":"bearer"
    }