
from sqlalchemy import String, Integer, ForeignKey, Column, Date, Time, Float
from app.base import Base

class Bus_operator(Base):
    __tablename__ = "bus_operator"
    id = Column(Integer, primary_key=True)
    bus_operator_name = Column(String, nullable=False)
    owner_name = Column(String, nullable=False)
    phone_no = Column(String, nullable=False) # nullable=False means required field
    email_id = Column(String, nullable=False)
    address = Column(String, nullable=False)


class Bus(Base):
    __tablename__ = "bus"
    bus_id = Column(Integer, primary_key=True)
    bus_operator_id = Column(Integer, ForeignKey("bus_operator.id"))
    bus_type = Column(String, nullable=False)
    bus_status = Column(String, nullable=False)


class Route(Base):
    __tablename__ = "route"
    id = Column(Integer, primary_key=True)
    source = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    duration = Column(Integer, nullable=False)


class Route_stop(Base):
    __tablename__ = "route_stop"
    id = Column(Integer, primary_key=True)
    route_id = Column(Integer, ForeignKey("route.id"))
    stop_name = Column(String, nullable=False)
    stop_sequence = Column(Integer, nullable=False)
    arrival_offset = Column(Integer)
    departure_offset = Column(Integer)


class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True)
    user_name = Column(String, nullable=False)
    phone_no = Column(String, nullable=False)
    email_id = Column(String, nullable=False)
    dob = Column(Date, nullable=False)
    address = Column(String, nullable=False)
    password_hash = Column(String, nullable=False)


class Passenger(Base):
    __tablename__ = "passenger"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("user.id"))
    age = Column(Integer, nullable=False)
    gender = Column(String, nullable=False)
    phone_no = Column(String, nullable=False)
    email_id = Column(String, nullable=False)


class Driver(Base):
    __tablename__ = "driver"
    id = Column(Integer, primary_key=True)
    driver_name = Column(String, nullable=False)
    phone_no = Column(String, nullable=False)
    license_no = Column(String, nullable=False)
    address = Column(String, nullable=False)
    license_expiry = Column(Date, nullable=False)


class ScheduleDriver(Base):
    __tablename__ = "schedule_driver"
    id = Column(Integer, primary_key=True)
    driver_id = Column(Integer, ForeignKey("driver.id"))
    bus_schedule_id = Column(Integer, ForeignKey("bus_schedule.id"))
    driver_role = Column(String, nullable=False)


class BusSchedule(Base):
    __tablename__ = "bus_schedule"
    id = Column(Integer, primary_key=True)
    bus_id = Column(Integer, ForeignKey("bus.bus_id"))
    route_id = Column(Integer, ForeignKey("route.id"))
    journey_date = Column(Date, nullable=False)
    dept_time = Column(Time, nullable=False)
    arr_time = Column(Time, nullable=False)
    cost = Column(Float, nullable=False)


class BusSeat(Base):
    __tablename__ = "bus_seat"
    id = Column(Integer, primary_key=True)
    bus_id = Column(Integer, ForeignKey("bus.bus_id"))
    seat_no = Column(Integer, nullable=False)
    seat_type = Column(String, nullable=False)


class Booking(Base):
    __tablename__ = "booking"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("user.id"))
    bus_schedule_id = Column(Integer, ForeignKey("bus_schedule.id"))
    date = Column(Date, nullable=False)
    booking_status = Column(String, nullable=False)
    amount = Column(Float, nullable=False)


class SeatBooking(Base):
    __tablename__ = "seat_booking"
    id = Column(Integer, primary_key=True)
    booking_id = Column(Integer, ForeignKey("booking.id"))
    seat_id = Column(Integer, ForeignKey("bus_seat.id"))
    passenger_id = Column(Integer, ForeignKey("passenger.id"))
    fare = Column(Float, nullable=False)


class Payment(Base):
    __tablename__ = "payment"
    id = Column(Integer, primary_key=True)
    booking_id = Column(Integer, ForeignKey("booking.id"))
    transaction_id = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    pay_method = Column(String, nullable=False)
    status = Column(String, nullable=False)
    date = Column(Date, nullable=False)
