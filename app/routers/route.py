from fastapi import APIRouter
from sqlalchemy.orm import Session
from app.database import engine
from app import models

router=APIRouter(prefix="/route",tags=["Route"])



@router.post("/route")
def create_route(route_data:dict):
    db=Session(engine)
    route=models.Route(
        source=route_data["source"],
        destination=route_data["destination"],
        duration=route_data["duration"]
    )
    db.add(route)
    db.commit()
    result={
        "id":route.id,
        "source":route.source,
        "destination":route.destination,
        "duration":route.duration
    }
    db.close()
    return result


@router.get("/route")
def get_route():
    db=Session(engine)
    routes=db.query(
        models.Route.id,
        models.Route.source,
        models.Route.destination,
        models.Route.duration
    ).all()

    result=[]
    for route in routes:
        result.append({
            "id":route.id,
            "source":route.source,
            "destination":route.destination,
            "duration":route.duration
        })
    db.close()
    return result


@router.put("/route/{route_id}")
def update_route(route_id:int,route_data:dict):
    db=Session(engine)
    route=db.query(models.Route).filter(
        models.Route.id==route_id).first()
    if route:
        route.source=route_data["source"]
        route.destination=route_data["destination"]
        route.duration=route_data["duration"]
        db.commit()
        result={
            "message":"Route updated successfully",
            "id":route.id,
            "source":route.source,
            "destination":route.destination,
            "duration":route.duration
        }
        db.close()
        return result
    db.close()
    return {"message":"Route not found"}


@router.delete("/route/{route_id}")
def delete_route(route_id:int):
    db=Session(engine)
    route=db.query(models.Route).filter(
        models.Route.id==route_id).first()
    if route is None:
        db.close()
        return {"message":"Route not found"}
    db.delete(route)
    db.commit()
    db.close()
    return {"message":"Route deleted successfully"}
