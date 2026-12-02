"""
"<Return>"	The Enter key is pressed
"<Key>"	Any key is pressed
"<Up>", "<Down>", "<Left>", "<Right>"	An arrow key is pressed
"<Escape>"	The Esc key is pressed
"<Button-1>"	The left mouse button is clicked
event.x and event.y tell where the click was
"<Double-Button-1>"	The left mouse button is double-clicked
"<Motion>"	The mouse moves
"""

import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

count =0

def click(event):
    global count
    count +=1
    pos = f"x={event.x}, y={event.y}"
    label.config(text=f"Mouse clicked {count} times at {pos}")
    

'''
Note: 
In Tkinter, x and y are counted from the top left corner, 
and y grows downwards. 
In turtle, (0, 0) is in the middle and y grows upwards.
'''


window.bind("<Button-1>", click) #binds the left mouse button to the function click 

label = tk.Label(window, text="Click Anywhere")
label.pack()

window.mainloop()