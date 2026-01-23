import gradio as gr

def square(a):
    return a**2

iface = gr.Interface(fn = square, inputs = "number", outputs = "number") # function, inputs and outputs 

iface.launch()