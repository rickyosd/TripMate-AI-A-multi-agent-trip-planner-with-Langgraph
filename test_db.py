import sqlite3

conn = sqlite3.connect("tripmate.db")
print("OK")
conn.close()