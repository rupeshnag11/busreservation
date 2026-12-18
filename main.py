from fastapi import FastAPI
from sqlalchemy import inspect
from app.base import Base
from app.database import engine
from sqlalchemy.orm import Session #create and manage database sessions for executing SQLAlchemy queries and operations.
from app import models
from datetime import date,time
from app.auth.auth import router as auth_router

app= FastAPI()
app.include_router(auth_router)
Base.metadata.create_all(bind=engine) #Create the tables in PostgreSQL (skips if they already exist)

inspector =inspect(engine)
tables=inspector.get_table_names()
# bridge between your Python code and the database, allowing you to read metadata—like table names, columns, indexes, and foreign keys—without writing raw SQL queries.

print("All Database Tables:")

for table in tables:
    print(table)
print(len(tables))



@app.post("/bus_operator")
def create_bus_operator(operator_data:dict):
    #for key, value in operator_data.items():
    #    print((key, value))
    #print(isinstance(operator_data, dict)) #isinstance() checks the data type, not whether the actual value is valid.
    #return {"message": "Success"}
    #print(isinstance(operator_data["bus_operator_name"], str))
    #print(isinstance(operator_data["owner_name"], str))
    #print(isinstance(operator_data["phone_no"], str))
    #print(isinstance(operator_data["email_id"], str))
    #print(isinstance(operator_data["address"], str))
    #print(operator_data)
    #return{
    #    "message":"bus operator info",
    #   "status":operator_data
    #}
    db=Session(engine)
    operator=models.Bus_operator(                           #Creates a Python object.
        bus_operator_name=operator_data["bus_operator_name"],
        owner_name=operator_data["owner_name"],
        phone_no=operator_data["phone_no"],
        email_id=operator_data["email_id"],
        address=operator_data["address"]
    )
    db.add(operator) #
    db.commit()  #Save updated values
    result = {
        "id":operator.id,
        "bus_operator_name":operator.bus_operator_name,
        "owner_name":operator.owner_name,
        "phone_no":operator.phone_no,
        "email_id":operator.email_id,
        "address":operator.address
    }
    db.close()
    return result


@app.get("/bus_operator")
def get_bus_operator():
    db=Session(engine)#craetes a database session
    operators=db.query(
        models.Bus_operator.id,
        models.Bus_operator.bus_operator_name,
        models.Bus_operator.owner_name,
        models.Bus_operator.phone_no,
        models.Bus_operator.email_id,
        models.Bus_operator.address
    ).all()
    result=[]
    for operator in operators:
        result.append({
            "id":operator.id,
            "bus_operator_name":operator.bus_operator_name,
            "owner_name":operator.owner_name,
            "phone_no":operator.phone_no,
            "email_id":operator.email_id,
            "address":operator.address
        })
    db.close()
    return result


@app.put("/bus_operator/{operator_id}")
def update_bus_operator(operator_id:int,operator_data:dict):
    db = Session(engine)
    operator = db.query(models.Bus_operator).filter(
        models.Bus_operator.id==operator_id).first()  #first matching record from a datbase query
    if operator:
        operator.bus_operator_name=operator_data["bus_operator_name"]
        operator.owner_name=operator_data["owner_name"]
        operator.phone_no=operator_data["phone_no"]
        operator.email_id=operator_data["email_id"]
        operator.address=operator_data["address"]
        db.commit()
        return {
            "message":"Bus operator updated successfully",
            "id":operator.id,
            "bus_operator_name":operator.bus_operator_name,
            "owner_name":operator.owner_name,
            "phone_no": operator.phone_no,
            "email_id":operator.email_id,
            "address":operator.address
        }
    db.close()
    return {"message":"Bus operator not found"}
    

@app.delete("/bus_operator/{operator_id}")
def delete_bus_operator(operator_id:int):
    db = Session(engine)
    operator = db.query(models.Bus_operator).filter(
        models.Bus_operator.id==operator_id).first()
    if operator is None:
        db.close()
        return {"message":"Bus operator not found"}

    db.delete(operator)
    db.commit()
    db.close()
    return {"message":"Bus operator deleted successfully"}



#bus 

@app.post("/bus")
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


@app.get("/bus")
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


@app.put("/bus/{bus_id}")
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


@app.delete("/bus/{bus_id}")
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



#route

@app.post("/route")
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


@app.get("/route")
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


@app.put("/route/{route_id}")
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


@app.delete("/route/{route_id}")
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


#route stop

@app.post("/route_stop")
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


@app.get("/route_stop")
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


@app.put("/route_stop/{stop_id}")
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


@app.delete("/route_stop/{stop_id}")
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


#BUS SCHEDULE

@app.post("/bus_schedule")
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


@app.get("/bus_schedule")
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


@app.put("/bus_schedule/{schedule_id}")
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


@app.delete("/bus_schedule/{schedule_id}")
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


#bus seat

@app.post("/bus_seat")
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


@app.get("/bus_seat")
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


@app.put("/bus_seat/{seat_id}")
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


@app.delete("/bus_seat/{seat_id}")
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



#user

@app.post("/user")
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


@app.get("/user")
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


@app.put("/user/{user_id}")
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


@app.delete("/user/{user_id}")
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


#passenger

@app.post("/passenger")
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


@app.get("/passenger")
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


@app.put("/passenger/{passenger_id}")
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


@app.delete("/passenger/{passenger_id}")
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


@app.post("/driver")
def create_driver(driver_data:dict):
    db=Session(engine)
    driver=models.Driver(
        driver_name=driver_data["driver_name"],
        phone_no=driver_data["phone_no"],
        license_no=driver_data["license_no"],
        address=driver_data["address"],
        license_expiry=date.fromisoformat(driver_data["license_expiry"])
    )
    db.add(driver)
    db.commit()
    result={
        "id":driver.id,
        "driver_name":driver.driver_name,
        "phone_no":driver.phone_no,
        "license_no":driver.license_no,
        "address":driver.address,
        "license_expiry":driver.license_expiry
    }
    db.close()
    return result


@app.get("/driver")
def get_driver():
    db=Session(engine)
    drivers=db.query(
        models.Driver.id,
        models.Driver.driver_name,
        models.Driver.phone_no,
        models.Driver.license_no,
        models.Driver.address,
        models.Driver.license_expiry
    ).all()
    result=[]
    for driver in drivers:
        result.append({
            "id":driver.id,
            "driver_name":driver.driver_name,
            "phone_no":driver.phone_no,
            "license_no":driver.license_no,
            "address":driver.address,
            "license_expiry":driver.license_expiry
        })
    db.close()
    return result


@app.put("/driver/{driver_id}")
def update_driver(driver_id:int,driver_data:dict):
    db=Session(engine)
    driver=db.query(models.Driver).filter(
        models.Driver.id==driver_id).first()
    if driver:
        driver.driver_name=driver_data["driver_name"]
        driver.phone_no=driver_data["phone_no"]
        driver.license_no=driver_data["license_no"]
        driver.address=driver_data["address"]
        driver.license_expiry=date.fromisoformat(driver_data["license_expiry"])
        db.commit()
        result={
            "message":"Driver updated successfully",
            "id":driver.id,
            "driver_name":driver.driver_name,
            "phone_no":driver.phone_no,
            "license_no":driver.license_no,
            "address":driver.address,
            "license_expiry":driver.license_expiry
        }
        db.close()
        return result

    db.close()
    return {"message": "Driver not found"}


@app.delete("/driver/{driver_id}")
def delete_driver(driver_id:int):
    db=Session(engine)
    driver=db.query(models.Driver).filter(
        models.Driver.id==driver_id).first()
    if driver is None:
        db.close()
        return {"message":"Driver not found"}
    db.delete(driver)
    db.commit()
    db.close()
    return {"message":"Driver deleted successfully"}



#schdeule driver

@app.post("/schedule_driver")
def create_schedule_driver(driver_data:dict):
    db=Session(engine)
    driver=db.query(models.Driver).filter(
        models.Driver.id==driver_data["driver_id"]).first()
    if driver is None:
        db.close()
        return {"message":"Driver not found"}
    schedule=db.query(models.BusSchedule).filter(
        models.BusSchedule.id==driver_data["bus_schedule_id"]).first()
    if schedule is None:
        db.close()
        return {"message":"Bus schedule not found"}
    schedule_driver=models.ScheduleDriver(
        driver_id=driver_data["driver_id"],
        bus_schedule_id=driver_data["bus_schedule_id"],
        driver_role=driver_data["driver_role"]
    )
    db.add(schedule_driver)
    db.commit()
    result={
        "id":schedule_driver.id,
        "driver_id":schedule_driver.driver_id,
        "bus_schedule_id":schedule_driver.bus_schedule_id,
        "driver_role":schedule_driver.driver_role
    }
    db.close()
    return result


@app.get("/schedule_driver")
def get_schedule_driver():
    db=Session(engine)
    drivers=db.query(
        models.ScheduleDriver.id,
        models.ScheduleDriver.driver_id,
        models.ScheduleDriver.bus_schedule_id,
        models.ScheduleDriver.driver_role ).all()
    result=[]
    for driver in drivers:
        result.append({
            "id":driver.id,
            "driver_id":driver.driver_id,
            "bus_schedule_id":driver.bus_schedule_id,
            "driver_role":driver.driver_role
        })
    db.close()
    return result


@app.put("/schedule_driver/{schedule_driver_id}")
def update_schedule_driver(schedule_driver_id:int,driver_data:dict):
    db=Session(engine)
    schedule_driver=db.query(models.ScheduleDriver).filter(
        models.ScheduleDriver.id==schedule_driver_id).first()
    if schedule_driver:
        driver=db.query(models.Driver).filter(
            models.Driver.id==driver_data["driver_id"]).first()
        if driver is None:
            db.close()
            return {"message":"Driver not found"}
        schedule=db.query(models.BusSchedule).filter(
            models.BusSchedule.id==driver_data["bus_schedule_id"]).first()
        if schedule is None:
            db.close()
            return {"message":"Bus schedule not found"}
        schedule_driver.driver_id=driver_data["driver_id"]
        schedule_driver.bus_schedule_id=driver_data["bus_schedule_id"]
        schedule_driver.driver_role=driver_data["driver_role"]
        db.commit()
        result={
            "message":"Schedule driver updated successfully",
            "id":schedule_driver.id,
            "driver_id":schedule_driver.driver_id,
            "bus_schedule_id":schedule_driver.bus_schedule_id,
            "driver_role":schedule_driver.driver_role
        }
        db.close()
        return result
    db.close()
    return {"message":"Schedule driver not found"}


@app.delete("/schedule_driver/{schedule_driver_id}")
def delete_schedule_driver(schedule_driver_id:int):
    db=Session(engine)
    schedule_driver=db.query(models.ScheduleDriver).filter(
        models.ScheduleDriver.id==schedule_driver_id).first()
    if schedule_driver is None:
        db.close()
        return {"message":"Schedule driver not found"}
    db.delete(schedule_driver)
    db.commit()
    db.close()
    return {"message":"Schedule driver deleted successfully"}



#booking 
@app.post("/booking")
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

@app.get("/booking")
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


@app.put("/booking/{booking_id}")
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


@app.delete("/booking/{booking_id}")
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



#seat booking
@app.post("/seat_booking")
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


@app.get("/seat_booking")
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


@app.put("/seat_booking/{seat_booking_id}")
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


@app.delete("/seat_booking/{seat_booking_id}")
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




@app.post("/payment")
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


@app.get("/payment")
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


@app.put("/payment/{payment_id}")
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


@app.delete("/payment/{payment_id}")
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