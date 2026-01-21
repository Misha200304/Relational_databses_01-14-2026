import sqlite3

conn = sqlite3.connect("playoffs.db")
cur = conn.cursor()
create_table_query = """
    CREATE TABLE IF NOT EXISTS teams (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        city TEXT,
        name TEXT);
"""

cur.execute(create_table_query)
conn.commit()
conn.close()