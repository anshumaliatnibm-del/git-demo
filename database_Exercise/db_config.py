
import sqlite3

# create the db and set the connection
def create_db_connection():
    conn = sqlite3.connect("yoobee_student.db")
    return conn

# create student table to store the data 
#Create a student table with ID, name, address and age.

def create_student_table():
    conn = create_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS student_master (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            address TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
