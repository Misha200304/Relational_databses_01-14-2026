import sqlite3

conn = sqlite3.connect("playoffs.db")
cur = conn.cursor()
insert_query = """
    INSERT INTO teams (city, name)
    VALUES 
    ("Los Angeles", "Rams"),
    ("Seattle", "Seahawks"),
    ("Denver", "Broncos"),
    ("New England", "Patriots");
"""
cur.execute(insert_query)
conn.commit()
conn.close()