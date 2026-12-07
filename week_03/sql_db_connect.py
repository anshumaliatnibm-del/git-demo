import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()

# sql = "DROP TABLE IF EXISTS users"
# cursor.execute(sql)


# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY,
#         name TEXT NOT NULL    )""")

# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY,
#         name TEXT NOT NULL,
#         address TEXT NOT NULL,
#         email TEXT UNIQUE NOT NULL
#     )
# """)
 
# cursor.execute("""
#     AlTER TABLE users ADD COLUMN phone TEXT
# """) 
 
# users = [
#     ("John Doe", "123 Main St", "john.doe@example.com", "555-1234"),
#     ("Jane Smith", "456 Oak Ave", "jane.smith@example.com", "555-5678"),
#     ("Bob Johnson", "789 Pine Rd", "bob.johnson@example.com", "555-9012"),
#     ("Alice Brown", "321 Elm St", "alice.brown@example.com", "555-3456")]

# cursor.executemany("""
#     INSERT INTO users (name, address, email, phone) 
#     VALUES (?, ?, ?, ?)
#     ON CONFLICT(email) DO NOTHING
# """, users)

# cursor.execute("SELECT * FROM users")
# result = cursor.fetchone()
# print(result)
# result_all = cursor.fetchall()
# print(result_all)


cursor.execute("SELECT * FROM users")

for row in cursor.fetchall():
    print(row)


# cursor.execute("""
#      CREATE TABLE IF NOT EXISTS orders (
#          id INTEGER PRIMARY KEY,
#          user_id INTEGER NOT NULL REFERENCES users(id),
#          total_cents INTEGER NOT NULL  )
#          """)

# cursor.execute("""
# INSERT INTO orders (user_id,total_cents)
# SELECT id,2450
# FROM users
# where email =?
#  """ , ("alice.brown@example.com",))

cursor.execute("SELECT * FROM orders")
result = cursor.fetchone()
print(result)
result_all = cursor.fetchall()
print(result_all)


conn.commit()
conn.close()
