import psycopg2

connection = psycopg2.connect(
    dbname="school",
    user="postgres",
    password="postgres123",    
    host="localhost",
    port="5432"
)

print("Connected to PostgreSQL successfully")

connection.close()


