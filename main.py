import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="school",
        user="postgres",
        password="postgres123",
        host="localhost",
        port="5432"
    )

def add_student():

    connection = get_connection()

    cursor = connection.cursor()

    try:
       name = input("Enter student name: ")
       age = int(input("Enter age: "))
       marks = int(input("Enter marks: "))

    except ValueError:
       print("Please enter valid numbers")
       return

    query = """
    INSERT INTO students (name, age, marks)
    VALUES (%s, %s, %s)
    """

    cursor.execute(query, (name, age, marks))

    connection.commit()

    print("Student added successfully")

    cursor.close()
    connection.close()


def view_students():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students ORDER BY id")

    students = cursor.fetchall()

    for student in students:

        age = student[3]

        if age is None:
             age = "Not Available"

        print(f"""
ID    : {student[0]}
Name  : {student[1]}
Marks : {student[2]}
Age   : {age}
-------------------------
""")

    cursor.close()
    connection.close()

def search_student():

    connection = get_connection()

    cursor = connection.cursor()

    name = input("Enter student name to search: ")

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

def update_student():

    connection = get_connection()

    cursor = connection.cursor()

    student_id = int(input("Enter student ID: "))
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

def delete_student():

    connection = get_connection()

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

while True:

    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()  

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice")
