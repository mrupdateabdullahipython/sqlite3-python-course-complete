import sqlite3

def database_connection():
    """CREATE DATABASE CONNECTION"""
    conn = sqlite3.connect("college.db")
    return conn
    

def create_cursor(conn):
    """CREATE CURSOR CONNECTIONS"""
    cursor = conn.cursor()
    return cursor


def student_table(conn):
    """CREATE STUDENT TABLE"""
    cursor = create_cursor(conn)
    
    try:
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS students(
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                gender TEXT NOT NULL,
                course TEXT NOT NULL)"""
        )
        print("student created successfully!")
    finally:
        conn.commit()


def add_values(conn,name,email,gender,course):
    """insert values into tables"""
    cursor = create_cursor(conn)
    cursor.execute(
        """INSERT INTO students(name,email,gender,course) VALUES(?,?,?,?)""",(name,email,gender,course)
    )
    conn.commit()
        
def all_student(conn):
    """get all students"""
    cursor = create_cursor(conn)
    cursor.execute("SELECT * FROM students")
    total_student = cursor.fetchall()
    return total_student

# call functions methods      
conn = database_connection()
cursor = create_cursor(conn)
student_table(conn)
add_values(conn,'Abdullahi Usman','updatecode@gmail.com','Male','Software and Web development')
add_values(conn,'Jiddah A Abubakar','jiddacodes@gmail.com','Female','Data and Data Engineering')
add_values(conn,'Musataphpa Ibrahim','epedcele@gmail.com','Male','Epidemiology and Diseases control')
add_values(conn,'Adamu Aliyu','ademusguy@gmail.com','Male','Networking and cloud computing')
all_student(conn)

total_student = all_student(conn)
if total_student:
    print("These are all students in the table")
    print(total_student)
else:
    print("student not executed")
        
conn.close()