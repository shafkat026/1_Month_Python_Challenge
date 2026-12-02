import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.geometry("300x200")

def show():
  messagebox.showinfo(
    "Info", "Hello, World!")
#showinfo() to show a message

def show_error():
  messagebox.showerror(
    "Error", "An error occurred!")

def show_warning():
  messagebox.showwarning(
    "Warning", "This is a warning!")


button = tk.Button(window, text="Show",
                   command=show)
button.grid(row=0, column=0, padx=10, pady=10)

button2 = tk.Button(window, text="Show Error",
                   command=show_error)
button2.grid(row=0, column=1, padx=10, pady=10)

button3 = tk.Button(window, text="Show Warning",
                   command=show_warning)
button3.grid(row=0, column=2, padx=10, pady=10)

window.mainloop()