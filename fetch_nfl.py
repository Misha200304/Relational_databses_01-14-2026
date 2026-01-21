import sqlite3
from numpy import character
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
# records_df = df = pd.DataFrame(records, columns=["id", "city", "name"])
# print(records_df["city"]) 

characters_list = []
for record in records:
    characters_list.append((len(record[1])))

# list of tupples
tuples_list = []
for record in records:
    tuples_list.append((record[1], len(record[1])))

print(tuple(characters_list))

