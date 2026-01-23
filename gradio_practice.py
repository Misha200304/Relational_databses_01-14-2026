import gradio as gr
import sqlite3
import pandas as pd

# def square(a):
    #return a**2

# def five(a):
    #return 5

def fetch_points():
    conn = sqlite3.connect("points.db")
    cursor = conn.cursor()

    query = """
        SELECT *
        FROM points;
    """

    cursor.execute(query)
    records = cursor.fetchall()
    conn.close()
    records_df = pd.DataFrame(records, columns = ['id', 'x','y'])
    return records_df
    

# iface = gr.Interface(fn = square, inputs = gr.Number(), outputs = gr.Number()) # function, inputs and outputs 
# if we dont want an input 
iface = gr.Interface(fn = fetch_points, inputs = [], outputs = gr.Dataframe(headers = ['id', 'x','y'])) # function, inputs and outputs 
iface.launch()