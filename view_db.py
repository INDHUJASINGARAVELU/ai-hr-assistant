import sqlite3

conn = sqlite3.connect("hr.db")
c = conn.cursor()

print("---- CHAT DATA ----")
for row in c.execute("SELECT * FROM chat"):
    print(row)

print("\n---- RESUME DATA ----")
for row in c.execute("SELECT * FROM resume"):
    print(row)

conn.close()