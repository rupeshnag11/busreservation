from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models
from datetime import date

router=APIRouter(prefix="/payment",tags=["Payment"])


@router.post("/payment")
def create_payment(payment_data:dict):
    db=Session(engine)
    booking=db.query(models.Booking).filter(
        models.Booking.id==payment_data["booking_id"]).first()
    if booking is None:
        db.close()
        return {"message":"Booking not found"}
    
    payment=models.Payment(
        booking_id=payment_data["booking_id"],
        transaction_id=payment_data["transaction_id"],
        amount=payment_data["amount"],
        pay_method=payment_data["pay_method"],
        status=payment_data["status"],
        date=date.fromisoformat(payment_data["date"])
    )
    db.add(payment)
    db.commit()

    result={
        "id":payment.id,
        "booking_id":payment.booking_id,
        "transaction_id":payment.transaction_id,
        "amount":payment.amount,
        "pay_method":payment.pay_method,
        "status":payment.status,
        "date":payment.date
    }
    db.close()
    return result


@router.get("/payment")
def get_payment():
    db=Session(engine)
    payments=db.query(
        models.Payment.id,
        models.Payment.booking_id,
        models.Payment.transaction_id,
        models.Payment.amount,
        models.Payment.pay_method,
        models.Payment.status,
        models.Payment.date
    ).all()

    result=[]
    for payment in payments:
        result.append({
            "id":payment.id,
            "booking_id":payment.booking_id,
            "transaction_id":payment.transaction_id,
            "amount":payment.amount,
            "pay_method":payment.pay_method,
            "status":payment.status,
            "date":payment.date
        })

    db.close()
    return result


@router.put("/payment/{payment_id}")
def update_payment(payment_id:int,payment_data:dict):
    db=Session(engine)
    payment=db.query(models.Payment).filter(
        models.Payment.id==payment_id).first()
    if payment:
        booking=db.query(models.Booking).filter(
            models.Booking.id==payment_data["booking_id"]).first()
        if booking is None:
            db.close()
            return {"message":"Booking not found"}
        payment.booking_id=payment_data["booking_id"]
        payment.transaction_id=payment_data["transaction_id"]
        payment.amount=payment_data["amount"]
        payment.pay_method=payment_data["pay_method"]
        payment.status=payment_data["status"]
        payment.date=date.fromisoformat(payment_data["date"])

        db.commit()

        result={
            "message":"Payment updated successfully",
            "id":payment.id,
            "booking_id":payment.booking_id,
            "transaction_id":payment.transaction_id,
            "amount":payment.amount,
            "pay_method":payment.pay_method,
            "status":payment.status,
            "date":payment.date
        }
        db.close()
        return result
    db.close()
    return {"message":"Payment not found"}


@router.delete("/payment/{payment_id}")
def delete_payment(payment_id:int):
    db=Session(engine)
    payment=db.query(models.Payment).filter(
        models.Payment.id==payment_id).first()
    if payment is None:
        db.close()
        return {"message":"Payment not found"}

    db.delete(payment)
    db.commit()
    db.close()
    return {"message":"Payment deleted successfully"} 