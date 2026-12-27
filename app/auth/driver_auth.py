from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.auth.schema import DriverCreate,DriverLogin
from app.auth.utils import hashed_password,verify_password,create_access_token,create_refresh_token
from app.database import get_db
from app import models

router=APIRouter(prefix="/driver/auth",tags=["Driver Authentication"])

#driver registration
@router.post("/register")
def register_driver(driver_data:DriverCreate,db:Session=Depends(get_db)):
    driver=db.query(models.Driver).filter(models.Driver.phone_no==driver_data.phone_no).first()
    if driver:
        raise HTTPException(status_code=400,detail="phone number already exists")
    new_driver=models.Driver(
        driver_name=driver_data.driver_name,
        phone_no=driver_data.phone_no,
        license_no=driver_data.license_no,
        address=driver_data.address,
        license_expiry=driver_data.license_expiry,
        password_hash=hashed_password(driver_data.password)
    )
    db.add(new_driver)
    db.commit()
    db.refresh(new_driver)
    result={
        "id":new_driver.id,
        "driver_name":new_driver.driver_name,
        "phone_no":new_driver.phone_no,
        "license_no":new_driver.license_no,
        "address":new_driver.address,
        "license_expiry":new_driver.license_expiry,
        "message":"registered successfully"
    }
    return result


#driver login
@router.post("/login")
def login_driver(login_data:DriverLogin,db:Session=Depends(get_db)):
    driver=db.query(models.Driver).filter(models.Driver.phone_no==login_data.phone_no).first()
    if driver is None:
        raise HTTPException(status_code=401,detail="Invalid phone number or password")
    if not verify_password(login_data.password,driver.password_hash):
        raise HTTPException(status_code=401,detail="Invalid phone number or password")
    access_token=create_access_token({"sub":str(driver.id),"role":"driver"})
    refresh_token=create_refresh_token({"sub":str(driver.id),"role":"driver"})
    result={
        "message":"Login successful",
        "driver_id":driver.id,
        "driver_name":driver.driver_name,
        "access_token":access_token,
        "refresh_token":refresh_token,
        "token_type":"bearer"
    }
    return result
