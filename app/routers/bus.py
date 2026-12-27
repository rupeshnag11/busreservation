from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models

router=APIRouter(prefix="/bus",tags=["Bus"])


@router.post("/bus")
def create_bus(bus_data:dict):
    db=Session(engine)
    operator=db.query(models.Bus_operator).filter(
        models.Bus_operator.id==bus_data["bus_operator_id"]).first()

    if operator is None:
        db.close()
        return {"message":"Bus operator not found"}

    bus=models.Bus(
        bus_operator_id=bus_data["bus_operator_id"],
        bus_type=bus_data["bus_type"],
        bus_status=bus_data["bus_status"]
    )
    db.add(bus)
    db.commit()
    result={
        "bus_id":bus.bus_id,
        "bus_operator_id":bus.bus_operator_id,
        "bus_type":bus.bus_type,
        "bus_status":bus.bus_status
    }
    db.close()
    return result


@router.get("/bus")
def get_bus():
    db=Session(engine)
    buses=db.query(
        models.Bus.bus_id,
        models.Bus.bus_operator_id,
        models.Bus.bus_type,
        models.Bus.bus_status
    ).all()
    result=[]
    for bus in buses:
        result.append({
            "bus_id":bus.bus_id,
            "bus_operator_id":bus.bus_operator_id,
            "bus_type":bus.bus_type,
            "bus_status":bus.bus_status
        })

    db.close()
    return result


@router.put("/bus/{bus_id}")
def update_bus(bus_id:int,bus_data:dict):
    db=Session(engine)
    bus=db.query(models.Bus).filter(
        models.Bus.bus_id==bus_id).first()
    if bus:
        operator=db.query(models.Bus_operator).filter(
            models.Bus_operator.id==bus_data["bus_operator_id"]
        ).first()

        if operator is None:
            db.close()
            return {"message":"Bus operator not found"}

        bus.bus_operator_id=bus_data["bus_operator_id"]
        bus.bus_type=bus_data["bus_type"]
        bus.bus_status=bus_data["bus_status"]

        db.commit()

        result={
            "message":"Bus updated successfully",
            "bus_id":bus.bus_id,
            "bus_operator_id":bus.bus_operator_id,
            "bus_type":bus.bus_type,
            "bus_status":bus.bus_status
        }

        db.close()
        return result

    db.close()
    return {"message":"Bus not found"}


@router.delete("/bus/{bus_id}")
def delete_bus(bus_id:int):
    db=Session(engine)
    bus=db.query(models.Bus).filter(
        models.Bus.bus_id==bus_id).first()
    
    if bus is None:
        db.close()
        return {"message":"Bus not found"}

    db.delete(bus)
    db.commit()
    db.close()
    return {"message":"Bus deleted successfully"}
