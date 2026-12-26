from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models

router=APIRouter(prefix="/route_stop",tags=["Route Stop"])


@router.post("/route_stop")
def create_route_stop(stop_data:dict):
    db=Session(engine)
    route=db.query(models.Route).filter(
        models.Route.id==stop_data["route_id"]
    ).first()
    if route is None:
        db.close()
        return {"message":"Route not found"}

    stop=models.Route_stop(
        route_id=stop_data["route_id"],
        stop_name=stop_data["stop_name"],
        stop_sequence=stop_data["stop_sequence"],
        arrival_offset=stop_data["arrival_offset"],
        departure_offset=stop_data["departure_offset"]
    )
    db.add(stop)
    db.commit()
    result={
        "id":stop.id,
        "route_id":stop.route_id,
        "stop_name":stop.stop_name,
        "stop_sequence":stop.stop_sequence,
        "arrival_offset":stop.arrival_offset,
        "departure_offset":stop.departure_offset
    }

    db.close()
    return result


@router.get("/route_stop")
def get_route_stop():
    db=Session(engine)

    stops=db.query(
        models.Route_stop.id,
        models.Route_stop.route_id,
        models.Route_stop.stop_name,
        models.Route_stop.stop_sequence,
        models.Route_stop.arrival_offset,
        models.Route_stop.departure_offset
    ).all()

    result=[]

    for stop in stops:
        result.append({
            "id":stop.id,
            "route_id":stop.route_id,
            "stop_name":stop.stop_name,
            "stop_sequence":stop.stop_sequence,
            "arrival_offset":stop.arrival_offset,
            "departure_offset":stop.departure_offset
        })

    db.close()
    return result


@router.put("/route_stop/{stop_id}")
def update_route_stop(stop_id:int,stop_data:dict):
    db=Session(engine)
    stop=db.query(models.Route_stop).filter(
        models.Route_stop.id==stop_id).first()
    if stop:
        route=db.query(models.Route).filter(
            models.Route.id==stop_data["route_id"]).first()
        if route is None:
            db.close()
            return {"message":"Route not found"}

        stop.route_id=stop_data["route_id"]
        stop.stop_name=stop_data["stop_name"]
        stop.stop_sequence=stop_data["stop_sequence"]
        stop.arrival_offset=stop_data["arrival_offset"]
        stop.departure_offset=stop_data["departure_offset"]
        db.commit()
        result={
            "message":"Route stop updated successfully",
            "id":stop.id,
            "route_id":stop.route_id,
            "stop_name":stop.stop_name,
            "stop_sequence":stop.stop_sequence,
            "arrival_offset":stop.arrival_offset,
            "departure_offset":stop.departure_offset
        }
        db.close()
        return result
    db.close()
    return {"message":"Route stop not found"}


@router.delete("/route_stop/{stop_id}")
def delete_route_stop(stop_id:int):
    db=Session(engine)
    stop=db.query(models.Route_stop).filter(
        models.Route_stop.id==stop_id).first()
    if stop is None:
        db.close()
        return {"message":"Route stop not found"}
    db.delete(stop)
    db.commit()
    db.close()
    return {"message":"Route stop deleted successfully"}

