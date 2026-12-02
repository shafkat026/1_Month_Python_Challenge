import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.geometry("300x200")

button1 = tk.Button(window, text="Classic")
button1.pack(pady=10)

button2 = ttk.Button(window, text="Themed")
button2.pack()


sizes = ["Small", "Medium", "Large"]

combo = ttk.Combobox(window, values=sizes)
combo.pack(pady=10)
combo.set("Medium")


def show(event):
  label1.config(text=combo.get())

combo1 = ttk.Combobox(window, values=sizes,
                     state="readonly")
combo1.pack(pady=10)
combo1.bind("<<ComboboxSelected>>", show)

label1 = ttk.Label(window)
label1.pack()

window.mainloop()