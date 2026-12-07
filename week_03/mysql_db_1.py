import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="kanika123"
)

mycursor = mydb.cursor()
 
mycursor.execute("CREATE DATABASE mydatabase")
