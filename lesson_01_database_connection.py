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


def course_table(conn):
    """student courses table """
    cursor = create_cursor(conn)
    try:
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS courses(
                course_id INTEGER PRIMARY KEY AUTOINCREMENT,
                course_name TEXT NOT NULL,
                course_code TEXT NOT NULL,
                course_durations INTEGER NOT NULL,
                course_fee REAL NOT NULL)"""
        )
        print("student courses created successfully!")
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
add_values(conn,'Aliyu Sulaiman','mrkexman@gmail.com','Male','Networking and cloud computing')
add_values(conn,'Abubakar Hassan Adam','ascap@gmail.com','Male','Networking and cloud computing')
add_values(conn,'Ibrahim Hassan','khaleelwaleed@gmail.com','Male','Software and Web Development')
add_values(conn,'Auwal Musa lawal','auwal@gmail.com','Male','Software and Web Development')
all_student(conn)

total_student = all_student(conn)
if total_student:
    print("These are all students in the table")
    print(total_student)
else:
    print("student not executed")
    
    
    
    
    
    
    
# courses table added here
def insert_courses(conn,course_name,course_code,course_durations,course_fee):
    """courses informations are added"""
    cursor = create_cursor(conn)
    cursor.execute(
        """INSERT INTO courses(course_name,course_code,course_durations,course_fee)VALUES(?,?,?,?)""",(course_name,course_code,course_durations,course_fee)
    )
    conn.commit()

def select_all_courses(conn):
    """select all courses"""
    cursor = create_cursor(conn)
    cursor.execute("SELECT * FROM courses")
    all_courses = cursor.fetchall()
    return all_courses
# add values
conn = database_connection()
course_table(conn)
cursor = create_cursor(conn)
cursor = create_cursor(conn)  
insert_courses(conn,'Machine Learning','ML221',4,34500)
insert_courses(conn,'Deep Learning','DL221',5,35500)
insert_courses(conn,'Data Analysis','Data AN22',3,16510.3)
insert_courses(conn,'Data science and Data Engineering','DSDE23',6,16450)
insert_courses(conn,'Git and Github','GG211',1,1640)
insert_courses(conn,'Digital Marketing','DM34',3,16450)
insert_courses(conn,'Cyber Security','cyb400',5,16450)
all_courses = select_all_courses(conn)
if all_courses:
    print("All course are in the course table")
    print(all_courses)
else:
    print("No courses exists!")
conn.close()