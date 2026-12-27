from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models
from datetime import date

router=APIRouter(prefix="/user",tags=["User"])


@router.post("/user")
def create_user(user_data:dict):
    db=Session(engine)
    user=models.User(
        user_name=user_data["user_name"],
        phone_no=user_data["phone_no"],
        email_id=user_data["email_id"],
        dob=date.fromisoformat(user_data["dob"]),
        address=user_data["address"]
    )
    db.add(user)
    db.commit()
    result={
        "id":user.id,
        "user_name":user.user_name,
        "phone_no":user.phone_no,
        "email_id":user.email_id,
        "dob":user.dob,
        "address":user.address
    }
    db.close()
    return result


@router.get("/user")
def get_user():
    db=Session(engine)
    users=db.query(
        models.User.id,
        models.User.user_name,
        models.User.phone_no,
        models.User.email_id,
        models.User.dob,
        models.User.address
    ).all()
    result=[]
    for user in users:
        result.append({
            "id":user.id,
            "user_name":user.user_name,
            "phone_no":user.phone_no,
            "email_id":user.email_id,
            "dob":user.dob,
            "address":user.address
        })
    db.close()
    return result


@router.put("/user/{user_id}")
def update_user(user_id:int,user_data:dict):
    db=Session(engine)
    user=db.query(models.User).filter(
        models.User.id==user_id).first()
    if user:
        user.user_name=user_data["user_name"]
        user.phone_no=user_data["phone_no"]
        user.email_id=user_data["email_id"]
        user.dob=date.fromisoformat(user_data["dob"])
        user.address=user_data["address"]
        db.commit()
        result={
            "message":"User updated successfully",
            "id":user.id,
            "user_name":user.user_name,
            "phone_no":user.phone_no,
            "email_id":user.email_id,
            "dob":user.dob,
            "address":user.address
        }
        db.close()
        return result
    db.close()
    return {"message":"User not found"}


@router.delete("/user/{user_id}")
def delete_user(user_id:int):
    db=Session(engine)
    user=db.query(models.User).filter(
        models.User.id==user_id).first()
    if user is None:
        db.close()
        return {"message":"User not found"}
    db.delete(user)
    db.commit()
    db.close()
    return {"message":"User deleted successfully"}

