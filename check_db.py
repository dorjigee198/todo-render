import sqlite3

conn = sqlite3.connect("tasks.db")
c = conn.cursor()

c.execute("SELECT * FROM tasks")
rows = c.fetchall()

print("Tasks in database:")
for row in rows:
    print(row)

conn.close()
