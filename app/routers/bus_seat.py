from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models

router=APIRouter(prefix="/bus_seat",tags=["Bus Seat"])

@router.post("/bus_seat")
def create_bus_seat(seat_data:dict):
    db=Session(engine)
    bus=db.query(models.Bus).filter(
        models.Bus.bus_id==seat_data["bus_id"]).first()
    if bus is None:
        db.close()
        return {"message":"Bus not found"}
    seat=models.BusSeat(
        bus_id=seat_data["bus_id"],
        seat_no=seat_data["seat_no"],
        seat_type=seat_data["seat_type"]
    )
    db.add(seat)
    db.commit()
    result={
        "id":seat.id,
        "bus_id":seat.bus_id,
        "seat_no":seat.seat_no,
        "seat_type":seat.seat_type
    }
    db.close()
    return result


@router.get("/bus_seat")
def get_bus_seat():
    db=Session(engine)
    seats=db.query(
        models.BusSeat.id,
        models.BusSeat.bus_id,
        models.BusSeat.seat_no,
        models.BusSeat.seat_type).all()
    result=[]
    for seat in seats:
        result.append({
            "id":seat.id,
            "bus_id":seat.bus_id,
            "seat_no":seat.seat_no,
            "seat_type":seat.seat_type
        })
    db.close()
    return result


@router.put("/bus_seat/{seat_id}")
def update_bus_seat(seat_id:int,seat_data:dict):
    db=Session(engine)
    seat=db.query(models.BusSeat).filter(
        models.BusSeat.id==seat_id).first()
    if seat:
        bus=db.query(models.Bus).filter(
            models.Bus.bus_id==seat_data["bus_id"]).first()
        if bus is None:
            db.close()
            return {"message":"Bus not found"}
        seat.bus_id=seat_data["bus_id"]
        seat.seat_no=seat_data["seat_no"]
        seat.seat_type=seat_data["seat_type"]
        db.commit()
        result={
            "message":"Bus seat updated successfully",
            "id":seat.id,
            "bus_id":seat.bus_id,
            "seat_no":seat.seat_no,
            "seat_type":seat.seat_type
        }
        db.close()
        return result
    db.close()
    return {"message":"Bus seat not found"}


@router.delete("/bus_seat/{seat_id}")
def delete_bus_seat(seat_id:int):
    db=Session(engine)
    seat=db.query(models.BusSeat).filter(
        models.BusSeat.id==seat_id).first()
    if seat is None:
        db.close()
        return {"message":"Bus seat not found"}
    db.delete(seat)
    db.commit()
    db.close()
    return {"message":"Bus seat deleted successfully"}
