import psycopg2

connection = psycopg2.connect(
    dbname="school",
    user="postgres",
    password="postgres123",
    host="localhost",
    port="5432"
)

cursor = connection.cursor()

name = input("Enter student name: ")
age = int(input("Enter age: "))
marks = int(input("Enter marks: "))

query = """
INSERT INTO students (name, age, marks)
VALUES (%s, %s, %s)
"""

cursor.execute(query, (name, age, marks))

connection.commit()

print("Student added successfully")

cursor.close()
connection.close()
