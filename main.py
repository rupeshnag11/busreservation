from fastapi import FastAPI
from sqlalchemy import inspect
from app.base import Base
from app.database import engine
from sqlalchemy.orm import Session #create and manage database sessions for executing SQLAlchemy queries and operations.
from app import models
app= FastAPI()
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