import sqlite3
connection=sqlite3.connect("lesson.db")
print("Connected Successfully")

connection.execute("""
CREATE TABLE book (
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT,
    price REAL
)
""")
print("table created successfully")

