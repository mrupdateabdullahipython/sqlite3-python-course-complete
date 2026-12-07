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


def notification_table(conn):
    "student notification table"
    cursor = create_cursor(conn)
    
    try:
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS notification()"""
        )
    finally:
        conn.commit()
        
        




    
    
    
    
    
