import psycopg2

connection = psycopg2.connect(
    dbname="school",
    user="postgres",
    password="postgres123",
    host="localhost",
    port="5432"
)

cursor = connection.cursor()

student_id = int(input("Enter student ID to delete: "))

query = """
DELETE FROM students
WHERE id = %s
"""

cursor.execute(query, (student_id,))

connection.commit()

print("Student deleted successfully")

cursor.close()
connection.close()
