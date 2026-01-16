import sqlite3

# 1. Connect to the existing database
conn = sqlite3.connect("points.db")

# 2. Create a cursor
cur = conn.cursor()

# Deleating row at the id number 6
insert_query = """
    DELETE FROM points WHERE id > 3;

"""

# 5. Execute inserts
cur.execute(insert_query)

# 6. Commit and close
conn.commit()
conn.close()
