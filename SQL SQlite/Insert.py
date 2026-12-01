import sqlite3
connection=sqlite3.connect("lesson.db")

connection.execute("""
INSERT INTO book(title,author,price)
VALUES ("python","alex",500)
""")

connection.execute("""
INSERT INTO book(title,author,price)
VALUES ("django","ramy",900)
""")

connection.execute("""
INSERT INTO book(title,author,price)
VALUES ("sql","sijana",800)
""")

connection.commit()

print("Books inserted success")

connection.close()