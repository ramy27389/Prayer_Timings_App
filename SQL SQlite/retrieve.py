import sqlite3
connection=sqlite3.connect("lesson.db")
cursor=connection.cursor()

cursor.execute("SELECT * FROM book")

record=cursor.fetchall()
for r in record:
    print(r)

onerecord=cursor.fetchone()
print(onerecord)

oned=cursor.fetchmany(2)
print(oned)


connection.close()