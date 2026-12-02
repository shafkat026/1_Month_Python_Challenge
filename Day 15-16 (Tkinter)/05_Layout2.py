'''
pack() puts the widgets after each other
grid() puts the widgets in rows and columns
'''

import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Window Title")
window.geometry("1000x600")


#A form in a frame, with a button under it
form = tk.Frame(window)
form.pack(pady=10)


label = tk.Label(form, text="login", bg="Black", fg="white")
label.grid(row=0, column=0, columnspan=2, sticky="ew", pady=10)

label1 = tk.Label(form, text="Name")
label1.grid(row=1, column=0)
entry1 = tk.Entry(form)
entry1.grid(row=1, column=1)

label2 = tk.Label(form, text="Email")
label2.grid(row=2, column=0)
entry2 = tk.Entry(form)
entry2.grid(row=2, column=1)

button = tk.Button(window, text="Send")
button.pack()


if __name__ == "__main__":
    window.mainloop()