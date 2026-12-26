from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models
from datetime import date

router=APIRouter(prefix="/passenger",tags=["Passenger"])


@router.post("/passenger")
def create_passenger(passenger_data:dict):
    db=Session(engine)
    user=db.query(models.User).filter(
        models.User.id==passenger_data["user_id"]).first()
    if user is None:
        db.close()
        return {"message":"User not found"}
    passenger=models.Passenger(
        user_id=passenger_data["user_id"],
        age=passenger_data["age"],
        gender=passenger_data["gender"],
        phone_no=passenger_data["phone_no"],
        email_id=passenger_data["email_id"]
    )
    db.add(passenger)
    db.commit()
    result={
        "id":passenger.id,
        "user_id":passenger.user_id,
        "age":passenger.age,
        "gender":passenger.gender,
        "phone_no":passenger.phone_no,
        "email_id":passenger.email_id
    }
    db.close()
    return result


@router.get("/passenger")
def get_passenger():
    db=Session(engine)
    passengers=db.query(
        models.Passenger.id,
        models.Passenger.user_id,
        models.Passenger.age,
        models.Passenger.gender,
        models.Passenger.phone_no,
        models.Passenger.email_id
    ).all()
    result=[]
    for passenger in passengers:
        result.append({
            "id":passenger.id,
            "user_id":passenger.user_id,
            "age":passenger.age,
            "gender":passenger.gender,
            "phone_no":passenger.phone_no,
            "email_id":passenger.email_id
        })
    db.close()
    return result


@router.put("/passenger/{passenger_id}")
def update_passenger(passenger_id:int,passenger_data:dict):
    db=Session(engine)
    passenger=db.query(models.Passenger).filter(
        models.Passenger.id==passenger_id).first()
    if passenger:
        user=db.query(models.User).filter(
            models.User.id==passenger_data["user_id"]).first()
        if user is None:
            db.close()
            return {"message":"User not found"}
        passenger.user_id=passenger_data["user_id"]
        passenger.age=passenger_data["age"]
        passenger.gender=passenger_data["gender"]
        passenger.phone_no=passenger_data["phone_no"]
        passenger.email_id=passenger_data["email_id"]
        db.commit()

        result={
            "message":"Passenger updated successfully",
            "id":passenger.id,
            "user_id":passenger.user_id,
            "age":passenger.age,
            "gender":passenger.gender,
            "phone_no":passenger.phone_no,
            "email_id":passenger.email_id
        }
        db.close()
        return result

    db.close()
    return {"message":"Passenger not found"}


@router.delete("/passenger/{passenger_id}")
def delete_passenger(passenger_id:int):
    db=Session(engine)
    passenger=db.query(models.Passenger).filter(
        models.Passenger.id==passenger_id).first()
    if passenger is None:
        db.close()
        return {"message":"Passenger not found"}
    db.delete(passenger)
    db.commit()
    db.close()
    return {"message":"Passenger deleted successfully"}
