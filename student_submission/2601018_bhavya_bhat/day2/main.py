from fastapi import FastAPI 
from pydantic import BaseModel, EmailStr
app = FastAPI()

class Input(BaseModel):
    name: str
    email: EmailStr
    course: str

import mysql.connector 

connection = mysql.connector.connect(
    host="localhost",
    user="root"
    password="",
    database="FastAPI"
)

def home():
    return {"message": "hello"}


@app.post("/insert")
def insert(data: Input):

    cursor = connection.cursor()

    query = "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)"

    values = (data.name, data.email, data.course)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()

    return {"message": "Data inserted successfully"}

@app.get("/insert")
def get_students():

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()

    return students
