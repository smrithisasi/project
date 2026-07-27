import sqlite3

conn = sqlite3.connect("lost_found.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(

id INTEGER PRIMARY KEY AUTOINCREMENT,

fullname TEXT NOT NULL,

email TEXT UNIQUE NOT NULL,

phone TEXT NOT NULL,

password TEXT NOT NULL

)
""")

conn.commit()

conn.close()

print("Database Created Successfully")