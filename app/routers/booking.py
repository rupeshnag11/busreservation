from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models
from datetime import date

router=APIRouter(prefix="/booking",tags=["Booking"])


@router.post("/booking")
def create_booking(booking_data:dict):
    db=Session(engine)
    user=db.query(models.User).filter(
        models.User.id==booking_data["user_id"]).first()
    if user is None:
        db.close()
        return {"message":"User not found"}
    schedule=db.query(models.BusSchedule).filter(
        models.BusSchedule.id==booking_data["bus_schedule_id"]).first()
    if schedule is None:
        db.close()
        return {"message":"Bus schedule not found"}
    booking=models.Booking(
        user_id=booking_data["user_id"],
        bus_schedule_id=booking_data["bus_schedule_id"],
        date=date.fromisoformat(booking_data["date"]),
        booking_status=booking_data["booking_status"],
        amount=booking_data["amount"]
    )
    db.add(booking)
    db.commit()
    result={
        "id":booking.id,
        "user_id":booking.user_id,
        "bus_schedule_id":booking.bus_schedule_id,
        "date":booking.date,
        "booking_status":booking.booking_status,
        "amount":booking.amount
    }
    db.close()
    return result

@router.get("/booking")
def get_booking():
    db=Session(engine)
    bookings=db.query(
        models.Booking.id,
        models.Booking.user_id,
        models.Booking.bus_schedule_id,
        models.Booking.date,
        models.Booking.booking_status,
        models.Booking.amount
    ).all()
    result=[]
    for booking in bookings:
        result.append({
            "id":booking.id,
            "user_id":booking.user_id,
            "bus_schedule_id":booking.bus_schedule_id,
            "date":booking.date,
            "booking_status":booking.booking_status,
            "amount":booking.amount
        })
    db.close()
    return result


@router.put("/booking/{booking_id}")
def update_booking(booking_id:int,booking_data:dict):
    db=Session(engine)
    booking=db.query(models.Booking).filter(
        models.Booking.id==booking_id).first()
    if booking:
        user=db.query(models.User).filter(
            models.User.id==booking_data["user_id"]).first()
        if user is None:
            db.close()
            return {"message":"User not found"}
        schedule=db.query(models.BusSchedule).filter(
            models.BusSchedule.id==booking_data["bus_schedule_id"]).first()
        if schedule is None:
            db.close()
            return {"message":"Bus schedule not found"}
        booking.user_id=booking_data["user_id"]
        booking.bus_schedule_id=booking_data["bus_schedule_id"]
        booking.date=date.fromisoformat(booking_data["date"])
        booking.booking_status=booking_data["booking_status"]
        booking.amount=booking_data["amount"]
        db.commit()
        result={
            "message":"Booking updated successfully",
            "id":booking.id,
            "user_id":booking.user_id,
            "bus_schedule_id":booking.bus_schedule_id,
            "date":booking.date,
            "booking_status":booking.booking_status,
            "amount":booking.amount
        }
        db.close()
        return result
    db.close()
    return {"message":"Booking not found"}


@router.delete("/booking/{booking_id}")
def delete_booking(booking_id:int):
    db=Session(engine)
    booking=db.query(models.Booking).filter(
        models.Booking.id==booking_id).first()
    if booking is None:
        db.close()
        return {"message":"Booking not found"}
    db.delete(booking)
    db.commit()
    db.close()
    return {"message":"Booking deleted successfully"}
