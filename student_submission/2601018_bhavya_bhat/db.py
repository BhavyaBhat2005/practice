import mysql.connector 

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="FastAPI"
)

#cursor = connection.cursor()

#query = """

#INSERT INTO students (name, email, course)
#VALUES (%s, %s, %s)

#"""

#values = ("Rahul", "rahul@gmail.com", "MCA")

#cursor.execute(query, values)

#connection.commit()


#print("Database connected successfully")
