
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()


# Input model
class Input(BaseModel):
    name: str
    email: EmailStr
    course: str


# connection to the database
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="FastAPI"
)


# health check api
@app.get("/health")
def health():
    return {
        "message": "server health is good"
    }


# read all students
@app.get("/students")
def get_students():

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()

    return students


# printing student detail
@app.get("/print")
def message():
    return {
        "message": "we will be printing something"
    }


# inserting student
@app.post("/insert")
def insert_student(data: Input):

    cursor = connection.cursor()

    query = "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)"

    values = (data.name, data.email, data.course)

    cursor.execute(query, values)

    connection.commit()

    cursor.close()

    return {
        "message": "data inserted successfully"
    }


# reading single student
@app.get("/student/{id}")
def get_student(id: int):

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students WHERE id = %s", (id,))

    student = cursor.fetchone()

    cursor.close()

    return student


# updating student
@app.put("/update/{id}")
def update_student(id: int, data: Input):

    cursor = connection.cursor()

    query = "UPDATE students SET name=%s, email=%s, course=%s WHERE id=%s"

    values = (data.name, data.email, data.course, id)

    cursor.execute(query, values)

    connection.commit()

    cursor.close()

    return {
        "message": "data updated successfully"
    }


# deletion
@app.delete("/delete/{id}")
def delete_student(id: int):

    cursor = connection.cursor()

    cursor.execute("DELETE FROM students WHERE id = %s", (id,))

    connection.commit()

    cursor.close()

    return {
        "message": "data deleted successfully"
    }
