import mysql.connector

def insert_student(name, age, email):

    # Connect to MySQL
    conn = mysql.connector.connect(
        host="localhost",
        user="admin",
        password="Password@123",
        database="StudentDB",
        port=3306
    )

    cursor = conn.cursor()

    # Insert query
    query = """
    INSERT INTO Students (Name, Age, Email)
    VALUES (%s, %s, %s)
    """

    values = (name, age, email)

    cursor.execute(query, values)

    # Save changes
    conn.commit()

    print("Student details inserted successfully!")

    cursor.close()
    conn.close()
