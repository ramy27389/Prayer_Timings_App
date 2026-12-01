import sqlite3
connection=sqlite3.connect("lesson.db")

connection.execute("""
INSERT INTO book(title,author,price)
VALUES ("python","alex",500)
""")

connection.commit()

print("Books inserted success")

connection.close()