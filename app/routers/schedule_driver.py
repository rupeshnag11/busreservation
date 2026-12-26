from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models

router=APIRouter(prefix="/schedule_driver",tags=["Schedule Driver"])

@router.post("/schedule_driver")
def create_schedule_driver(driver_data:dict):
    db=Session(engine)
    driver=db.query(models.Driver).filter(
        models.Driver.id==driver_data["driver_id"]).first()
    if driver is None:
        db.close()
        return {"message":"Driver not found"}
    schedule=db.query(models.BusSchedule).filter(
        models.BusSchedule.id==driver_data["bus_schedule_id"]).first()
    if schedule is None:
        db.close()
        return {"message":"Bus schedule not found"}
    schedule_driver=models.ScheduleDriver(
        driver_id=driver_data["driver_id"],
        bus_schedule_id=driver_data["bus_schedule_id"],
        driver_role=driver_data["driver_role"]
    )
    db.add(schedule_driver)
    db.commit()
    result={
        "id":schedule_driver.id,
        "driver_id":schedule_driver.driver_id,
        "bus_schedule_id":schedule_driver.bus_schedule_id,
        "driver_role":schedule_driver.driver_role
    }
    db.close()
    return result


@router.get("/schedule_driver")
def get_schedule_driver():
    db=Session(engine)
    drivers=db.query(
        models.ScheduleDriver.id,
        models.ScheduleDriver.driver_id,
        models.ScheduleDriver.bus_schedule_id,
        models.ScheduleDriver.driver_role ).all()
    result=[]
    for driver in drivers:
        result.append({
            "id":driver.id,
            "driver_id":driver.driver_id,
            "bus_schedule_id":driver.bus_schedule_id,
            "driver_role":driver.driver_role
        })
    db.close()
    return result


@router.put("/schedule_driver/{schedule_driver_id}")
def update_schedule_driver(schedule_driver_id:int,driver_data:dict):
    db=Session(engine)
    schedule_driver=db.query(models.ScheduleDriver).filter(
        models.ScheduleDriver.id==schedule_driver_id).first()
    if schedule_driver:
        driver=db.query(models.Driver).filter(
            models.Driver.id==driver_data["driver_id"]).first()
        if driver is None:
            db.close()
            return {"message":"Driver not found"}
        schedule=db.query(models.BusSchedule).filter(
            models.BusSchedule.id==driver_data["bus_schedule_id"]).first()
        if schedule is None:
            db.close()
            return {"message":"Bus schedule not found"}
        schedule_driver.driver_id=driver_data["driver_id"]
        schedule_driver.bus_schedule_id=driver_data["bus_schedule_id"]
        schedule_driver.driver_role=driver_data["driver_role"]
        db.commit()
        result={
            "message":"Schedule driver updated successfully",
            "id":schedule_driver.id,
            "driver_id":schedule_driver.driver_id,
            "bus_schedule_id":schedule_driver.bus_schedule_id,
            "driver_role":schedule_driver.driver_role
        }
        db.close()
        return result
    db.close()
    return {"message":"Schedule driver not found"}


@router.delete("/schedule_driver/{schedule_driver_id}")
def delete_schedule_driver(schedule_driver_id:int):
    db=Session(engine)
    schedule_driver=db.query(models.ScheduleDriver).filter(
        models.ScheduleDriver.id==schedule_driver_id).first()
    if schedule_driver is None:
        db.close()
        return {"message":"Schedule driver not found"}
    db.delete(schedule_driver)
    db.commit()
    db.close()
    return {"message":"Schedule driver deleted successfully"}
