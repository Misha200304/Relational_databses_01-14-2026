import sqlite3

# 1. Connect to (or create) the database
conn = sqlite3.connect("points.db")

# 2. Create a cursor object
cur = conn.cursor()

# 3. SQL query to create a table
create_table_query = """
CREATE TABLE IF NOT EXISTS points (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    x REAL,
    y REAL
);
"""

# 4. Execute the query
cur.execute(create_table_query)

# 5. Commit changes and close connection
conn.commit()
conn.close()

