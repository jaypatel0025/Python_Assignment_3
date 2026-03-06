import sqlite3

conn = sqlite3.connect("student.db")

cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS student(id INTEGER, name TEXT)")

cursor.execute("INSERT INTO student VALUES(1,'Jay')")
cursor.execute("INSERT INTO student VALUES(2,'Rahul')")

conn.commit()

cursor.execute("SELECT * FROM student")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()
