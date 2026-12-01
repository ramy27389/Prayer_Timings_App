import sqlite3
import os
folder=os.path.dirname(os.path.abspath(__file__))
dbpath=os.path.join(folder,"lesson.db")
connection=sqlite3.connect(dbpath)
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

