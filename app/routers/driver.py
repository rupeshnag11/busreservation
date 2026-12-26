from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models
from datetime import date

router=APIRouter(prefix="/driver",tags=["Driver"])

@router.post("/driver")
def create_driver(driver_data:dict):
    db=Session(engine)
    driver=models.Driver(
        driver_name=driver_data["driver_name"],
        phone_no=driver_data["phone_no"],
        license_no=driver_data["license_no"],
        address=driver_data["address"],
        license_expiry=date.fromisoformat(driver_data["license_expiry"])
    )
    db.add(driver)
    db.commit()
    result={
        "id":driver.id,
        "driver_name":driver.driver_name,
        "phone_no":driver.phone_no,
        "license_no":driver.license_no,
        "address":driver.address,
        "license_expiry":driver.license_expiry
    }
    db.close()
    return result


@router.get("/driver")
def get_driver():
    db=Session(engine)
    drivers=db.query(
        models.Driver.id,
        models.Driver.driver_name,
        models.Driver.phone_no,
        models.Driver.license_no,
        models.Driver.address,
        models.Driver.license_expiry
    ).all()
    result=[]
    for driver in drivers:
        result.append({
            "id":driver.id,
            "driver_name":driver.driver_name,
            "phone_no":driver.phone_no,
            "license_no":driver.license_no,
            "address":driver.address,
            "license_expiry":driver.license_expiry
        })
    db.close()
    return result


@router.put("/driver/{driver_id}")
def update_driver(driver_id:int,driver_data:dict):
    db=Session(engine)
    driver=db.query(models.Driver).filter(
        models.Driver.id==driver_id).first()
    if driver:
        driver.driver_name=driver_data["driver_name"]
        driver.phone_no=driver_data["phone_no"]
        driver.license_no=driver_data["license_no"]
        driver.address=driver_data["address"]
        driver.license_expiry=date.fromisoformat(driver_data["license_expiry"])
        db.commit()
        result={
            "message":"Driver updated successfully",
            "id":driver.id,
            "driver_name":driver.driver_name,
            "phone_no":driver.phone_no,
            "license_no":driver.license_no,
            "address":driver.address,
            "license_expiry":driver.license_expiry
        }
        db.close()
        return result

    db.close()
    return {"message": "Driver not found"}


@router.delete("/driver/{driver_id}")
def delete_driver(driver_id:int):
    db=Session(engine)
    driver=db.query(models.Driver).filter(
        models.Driver.id==driver_id).first()
    if driver is None:
        db.close()
        return {"message":"Driver not found"}
    db.delete(driver)
    db.commit()
    db.close()
    return {"message":"Driver deleted successfully"}
