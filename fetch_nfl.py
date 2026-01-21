import sqlite3
import pandas as pd

conn = sqlite3.connect("playoffs.db")
cur = conn.cursor()
fetch_query = """
    SELECT * 
    FROM teams;
"""

cur.execute(fetch_query)
records = cur.fetchall()
conn.close()

# we want the name of the list(records) and the column to creaete the DataFrame 
records_df = df = pd.DataFrame(records, columns=["id", "city", "name"])
print(records_df)