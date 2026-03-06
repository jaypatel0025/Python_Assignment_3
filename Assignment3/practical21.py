import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

cur.execute("CREATE TABLE student(id INTEGER, name TEXT)")

conn.close()
