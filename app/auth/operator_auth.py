from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.utils import hashed_password, verify_password, create_access_token, create_refresh_token
from app.database import get_db
from app import models
from app.auth.schema import OperatorCreate,OperatorLogin

router = APIRouter(prefix="/operator/auth", tags=["Operator Authentication"])

#operator registration
@router.post("/register")
def register_operator(operator_data:OperatorCreate,db:Session=Depends(get_db)):
    operator=db.query(models.Bus_operator).filter(models.Bus_operator.email_id==operator_data.email_id).first()
    if operator:
        raise HTTPException(status_code=400,detail="email already exists")
    new_operator=models.Bus_operator(
        bus_operator_name=operator_data.bus_operator_name,
        owner_name=operator_data.owner_name,
        phone_no=operator_data.phone_no,
        email_id=operator_data.email_id,
        address=operator_data.address,
        password_hash=hashed_password(operator_data.password)
    )
    db.add(new_operator)
    db.commit()
    db.refresh(new_operator)
    result={
        "id":new_operator.id,
        "bus_operator_name":new_operator.bus_operator_name,
        "owner_name":new_operator.owner_name,
        "phone_no":new_operator.phone_no,
        "email_id":new_operator.email_id,
        "address":new_operator.address,
        "message":"registered successfully"
    }
    return result

@router.post("/login")
def login_operator(login_data:OperatorLogin,db:Session=Depends(get_db)):
    operator=db.query(models.Bus_operator).filter(models.Bus_operator.email_id==login_data.email_id).first()
    if operator is None:
        raise HTTPException(status_code=401,detail="Invalid email or password")
    if not verify_password(login_data.password,operator.password_hash):
        raise HTTPException(status_code=401,detail="Invalid email or password")
    access_token=create_access_token({"sub":str(operator.id),"role":"operator"})
    refresh_token=create_refresh_token({"sub":str(operator.id),"role":"operator"})
    result={
        "message":"Login successful",
        "operator_id":operator.id,
        "operator_name":operator.bus_operator_name,
        "access_token":access_token,
        "refresh_token":refresh_token,
        "token_type":"bearer"
    }
    return result
