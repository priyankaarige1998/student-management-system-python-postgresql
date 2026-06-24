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

query = "SELECT * FROM students WHERE name = %s"

cursor.execute(query, (name,))

students = cursor.fetchall()

for student in students:
    print("ID:", student[0])
    print("Name:", student[1])
    print("Marks:", student[2])
    print("Age:", student[3])
    print("----------------")

cursor.close()
connection.close()
