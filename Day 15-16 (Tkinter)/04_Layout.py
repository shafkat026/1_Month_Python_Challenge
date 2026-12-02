'''
pack() puts the widgets after each other
grid() puts the widgets in rows and columns
'''

import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Window Title")
window.geometry("1000x600")

label = tk.Label(window, text="My App",
                 bg="#04AA6D",
                 fg="white")
label.pack(fill="x")
#fill="x" to stretch a widget across the whole width of the window

button1 = tk.Button(window, text="One")
button1.pack(side="left", padx=10)
button2 = tk.Button(window, text="Two")
button2.pack(side="left", padx=10)
button3 = tk.Button(window, text="Three")
button3.pack(side="top", padx=10)



if __name__ == "__main__":
    window.mainloop()