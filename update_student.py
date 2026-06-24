import psycopg2

connection = psycopg2.connect(
    dbname="school",
    user="postgres",
    password="postgres123",
    host="localhost",
    port="5432"
)

cursor = connection.cursor()

student_id = int(input("Enter student ID to update: "))
new_marks = int(input("Enter new marks: "))

query = """
UPDATE students
SET marks = %s
WHERE id = %s
"""

cursor.execute(query, (new_marks, student_id))

connection.commit()

print("Student updated successfully")

cursor.close()
connection.close()
