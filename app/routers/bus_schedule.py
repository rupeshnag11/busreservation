from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models

router=APIRouter(prefix="/bus_schedule",tags=["Bus Schedule"])


@router.post("/bus_schedule")
def create_bus_schedule(schedule_data:dict):
    db=Session(engine)

    bus=db.query(models.Bus).filter(
        models.Bus.bus_id==schedule_data["bus_id"]
    ).first()

    if bus is None:
        db.close()
        return {"message":"Bus not found"}

    route=db.query(models.Route).filter(
        models.Route.id==schedule_data["route_id"]
    ).first()

    if route is None:
        db.close()
        return {"message":"Route not found"}

    schedule=models.BusSchedule(
        bus_id=schedule_data["bus_id"],
        route_id=schedule_data["route_id"],
        journey_date=schedule_data["journey_date"],
        dept_time=schedule_data["dept_time"],
        arr_time=schedule_data["arr_time"],
        cost=schedule_data["cost"]
    )

    db.add(schedule)
    db.commit()

    result={
        "id":schedule.id,
        "bus_id":schedule.bus_id,
        "route_id":schedule.route_id,
        "journey_date":schedule.journey_date,
        "dept_time":schedule.dept_time,
        "arr_time":schedule.arr_time,
        "cost":schedule.cost
    }

    db.close()
    return result


@router.get("/bus_schedule")
def get_bus_schedule():
    db=Session(engine)
    schedules=db.query(
        models.BusSchedule.id,
        models.BusSchedule.bus_id,
        models.BusSchedule.route_id,
        models.BusSchedule.journey_date,
        models.BusSchedule.dept_time,
        models.BusSchedule.arr_time,
        models.BusSchedule.cost
    ).all()

    result=[]

    for schedule in schedules:
        result.append({
            "id":schedule.id,
            "bus_id":schedule.bus_id,
            "route_id":schedule.route_id,
            "journey_date":schedule.journey_date,
            "dept_time":schedule.dept_time,
            "arr_time":schedule.arr_time,
            "cost":schedule.cost
        })

    db.close()
    return result


@router.put("/bus_schedule/{schedule_id}")
def update_bus_schedule(schedule_id:int,schedule_data:dict):
    db=Session(engine)
    schedule=db.query(models.BusSchedule).filter(
        models.BusSchedule.id==schedule_id).first()

    if schedule:
        bus=db.query(models.Bus).filter(
            models.Bus.bus_id==schedule_data["bus_id"]).first()

        if bus is None:
            db.close()
            return {"message":"Bus not found"}

        route=db.query(models.Route).filter(
            models.Route.id==schedule_data["route_id"]).first()

        if route is None:
            db.close()
            return {"message":"Route not found"}

        schedule.bus_id=schedule_data["bus_id"]
        schedule.route_id=schedule_data["route_id"]
        schedule.journey_date=schedule_data["journey_date"]
        schedule.dept_time=schedule_data["dept_time"]
        schedule.arr_time=schedule_data["arr_time"]
        schedule.cost=schedule_data["cost"]
        db.commit()

        result={
            "message":"Bus schedule updated successfully",
            "id":schedule.id,
            "bus_id":schedule.bus_id,
            "route_id":schedule.route_id,
            "journey_date":schedule.journey_date,
            "dept_time":schedule.dept_time,
            "arr_time":schedule.arr_time,
            "cost":schedule.cost
        }
        db.close()
        return result

    db.close()
    return {"message":"Bus schedule not found"}


@router.delete("/bus_schedule/{schedule_id}")
def delete_bus_schedule(schedule_id:int):
    db=Session(engine)
    schedule=db.query(models.BusSchedule).filter(
        models.BusSchedule.id==schedule_id).first()
    if schedule is None:
        db.close()
        return {"message":"Bus schedule not found"}

    db.delete(schedule)
    db.commit()
    db.close()
    return {"message":"Bus schedule deleted successfully"}
