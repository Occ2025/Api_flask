# create_db.py
import sqlite3

conn = sqlite3.connect('myDB.db')
with open('structureDB.sql', 'r', encoding='utf-8') as f:
    conn.executescript(f.read())
conn.commit()
conn.close()
print("DB creada: myDB.db")
