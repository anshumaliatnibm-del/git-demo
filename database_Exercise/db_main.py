
#Establish a connection to your database
#Create a student table with ID, name, address and age.
#Implement four separate python functions to add, update, delete and search for students.
#Test each function individually to make sure it works correctly.
#Remember to commit your changes after inserting, updating or deleting records.
#Close the database connection when you finish.

from db_config import create_db_connection
import sqlite3

def add_student(name,address,age):
    conn = create_db_connection()
    cursor = conn.cursor()
   
    cursor.execute("INSERT INTO student_master (name, address,age) VALUES (?,?,?)", (name,address,age))
    conn.commit()
    print(" New student record added successfully.")
    conn.close()

def view_student():
    conn = create_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM student_master")
    rows = cursor.fetchall()
    conn.close()
    return rows

def search_student(name):
    conn = create_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM student_master WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()
    conn.close()
    return rows

def search_student_id(student_id):
    conn = create_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM student_master WHERE id =  ?", (student_id,))
    rows = cursor.fetchall()
    conn.close()
    return rows


def update_student(student_id,address,age):
    conn = create_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE student_master SET address =? ,age =?  WHERE id = ?", (address,age,student_id))
    conn.commit()
    conn.close()
    print(" Student record updated.")

def delete_student(student_id):
    conn = create_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM student_master WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    print(" Student record deleted.")
