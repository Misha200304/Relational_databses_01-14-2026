import sqlite3

# 1. Connect to the existing database
conn = sqlite3.connect("points.db")

# 2. Create a cursor
cur = conn.cursor()

# 3. SQL insert query (id is omitted on purpose)
insert_query = """
INSERT INTO points (x, y)
VALUES
(2,5)
"""

# 5. Execute inserts
cur.execute(insert_query)

# 6. Commit and close
conn.commit()
conn.close()

