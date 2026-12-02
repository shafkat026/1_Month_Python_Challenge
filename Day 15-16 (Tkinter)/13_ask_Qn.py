import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.geometry("300x200")

def ask():
  answer = messagebox.askyesno(
    "Question", "Do you like Python?")
  if answer:
    label.config(text="Great!")
  else:
    label.config(text="Oh no!")


button = tk.Button(window, text="Ask",
                   command=ask)
button.pack()

label = tk.Label(window)
label.pack(pady=10)

window.mainloop()