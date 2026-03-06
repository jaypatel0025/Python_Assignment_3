import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

cur.execute("INSERT INTO student VALUES(1,'Jay')")
cur.execute("INSERT INTO student VALUES(2,'Rahul')")

conn.commit()

cur.execute("SELECT * FROM student")

for row in cur.fetchall():
    print(row)

conn.close()
