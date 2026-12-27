from fastapi import FastAPI
from sqlalchemy import inspect
from app.base import Base
from app.database import engine #create and manage database sessions for executing SQLAlchemy queries and operations.
from app.auth.user_auth import router as auth_router
from app.auth.operator_auth import router as operator_auth_router
from app.auth.driver_auth import router as driver_auth_router

from app.routers import (
    bus_operator,
    bus,
    route,
    route_stop,
    bus_schedule,
    bus_seat,
    user,
    passenger,
    driver,
    schedule_driver,
    booking,
    seat_booking,
    payment
)

app= FastAPI()
app.include_router(auth_router)
app.include_router(operator_auth_router)
app.include_router(driver_auth_router)
Base.metadata.create_all(bind=engine) #Create the tables in PostgreSQL (skips if they already exist)

app.include_router(bus_operator.router)
app.include_router(bus.router)
app.include_router(route.router)
app.include_router(route_stop.router)
app.include_router(bus_schedule.router)
app.include_router(bus_seat.router)
app.include_router(user.router)
app.include_router(passenger.router)
app.include_router(driver.router)
app.include_router(schedule_driver.router)
app.include_router(booking.router)
app.include_router(seat_booking.router)
app.include_router(payment.router)

inspector =inspect(engine)
tables=inspector.get_table_names()
# bridge between your Python code and the database, allowing you to read metadata—like table names, columns, indexes, and foreign keys—without writing raw SQL queries.

print("All Database Tables:")

for table in tables:
    print(table)
print(len(tables))

