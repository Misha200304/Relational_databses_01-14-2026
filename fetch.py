# Extracting information from a database
# The data comes back as a list of tuples
import sqlite3

# 1. Connect to the existing database
conn = sqlite3.connect("points.db")

# 2. Create a cursor
cur = conn.cursor()

# SELECT *(ALL) FROM database
insert_query = """
    SELECT *
    FROM points;
"""

# 5. Execute inserts
cur.execute(insert_query)

# 6. Fetchall and close
results = cur.fetchall() # give it all the data, to see we need to store it in a variable
conn.close()

print(results) # print the results to see the output after the close