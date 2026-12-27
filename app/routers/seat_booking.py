from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models

router=APIRouter(prefix="/seat_booking",tags=["Seat Booking"])



@router.post("/seat_booking")
def create_seat_booking(seat_booking_data:dict):
    db=Session(engine)
    booking=db.query(models.Booking).filter(
        models.Booking.id==seat_booking_data["booking_id"]).first()
    if booking is None:
        db.close()
        return {"message":"Booking not found"}
    seat=db.query(models.BusSeat).filter(
        models.BusSeat.id==seat_booking_data["seat_id"]).first()
    if seat is None:
        db.close()
        return {"message":"Bus seat not found"}
    passenger=db.query(models.Passenger).filter(
        models.Passenger.id==seat_booking_data["passenger_id"]).first()
    if passenger is None:
        db.close()
        return {"message":"Passenger not found"}
    seat_booking=models.SeatBooking(
        booking_id=seat_booking_data["booking_id"],
        seat_id=seat_booking_data["seat_id"],
        passenger_id=seat_booking_data["passenger_id"],
        fare=seat_booking_data["fare"]
    )
    db.add(seat_booking)
    db.commit()
    result={
        "id":seat_booking.id,
        "booking_id":seat_booking.booking_id,
        "seat_id":seat_booking.seat_id,
        "passenger_id":seat_booking.passenger_id,
        "fare":seat_booking.fare
    }
    db.close()
    return result


@router.get("/seat_booking")
def get_seat_booking():
    db=Session(engine)
    seat_bookings=db.query(
        models.SeatBooking.id,
        models.SeatBooking.booking_id,
        models.SeatBooking.seat_id,
        models.SeatBooking.passenger_id,
        models.SeatBooking.fare 
    ).all()
    result=[]
    for seat_booking in seat_bookings:
        result.append({
            "id":seat_booking.id,
            "booking_id":seat_booking.booking_id,
            "seat_id":seat_booking.seat_id,
            "passenger_id":seat_booking.passenger_id,
            "fare":seat_booking.fare
        })
    db.close()
    return result


@router.put("/seat_booking/{seat_booking_id}")
def update_seat_booking(seat_booking_id:int,seat_booking_data:dict):
    db=Session(engine)
    seat_booking=db.query(models.SeatBooking).filter(
        models.SeatBooking.id==seat_booking_id).first()
    if seat_booking:
        booking=db.query(models.Booking).filter(
            models.Booking.id==seat_booking_data["booking_id"]).first()
        if booking is None:
            db.close()
            return {"message":"Booking not found"}
        seat=db.query(models.BusSeat).filter(
            models.BusSeat.id==seat_booking_data["seat_id"]).first()
        if seat is None:
            db.close()
            return {"message":"Bus seat not found"}
        passenger=db.query(models.Passenger).filter(
            models.Passenger.id==seat_booking_data["passenger_id"]).first()
        if passenger is None:
            db.close()
            return {"message":"Passenger not found"}
        seat_booking.booking_id=seat_booking_data["booking_id"]
        seat_booking.seat_id=seat_booking_data["seat_id"]
        seat_booking.passenger_id=seat_booking_data["passenger_id"]
        seat_booking.fare=seat_booking_data["fare"]
        db.commit()
        result={
            "message":"Seat booking updated successfully",
            "id":seat_booking.id,
            "booking_id":seat_booking.booking_id,
            "seat_id":seat_booking.seat_id,
            "passenger_id":seat_booking.passenger_id,
            "fare":seat_booking.fare
        }
        db.close()
        return result
    db.close()
    return {"message":"Seat booking not found"}


@router.delete("/seat_booking/{seat_booking_id}")
def delete_seat_booking(seat_booking_id:int):
    db=Session(engine)
    seat_booking=db.query(models.SeatBooking).filter(
        models.SeatBooking.id==seat_booking_id).first()
    if seat_booking is None:
        db.close()
        return {"message":"Seat booking not found"}
    db.delete(seat_booking)
    db.commit()
    db.close()
    return {"message":"Seat booking deleted successfully"}
