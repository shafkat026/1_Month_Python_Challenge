"""
tk.Menu(window) creates the menu bar, 
window.config(menu=menubar) puts it in the window
tk.Menu(menubar, tearoff=0) creates the File menu
add_command() adds an item
add_separator() adds a line between items
add_cascade() adds the File menu to the menu bar
tearoff=0 removes a dashed line at the top of the menu
"""
import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.geometry("300x200")

def about():
    messagebox.showinfo("About", 
            "This is a simple menu example.\n"
            "App, version 1.0")


menubar = tk.Menu(window)
window.config(menu=menubar)

file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="New")
file_menu.add_command(label="Open")
file_menu.add_command(label="Save")
file_menu.add_command(label="About", command=about)
file_menu.add_separator()
file_menu.add_command(
  label="Exit", command=window.destroy)

menubar.add_cascade(label="File",
                    menu=file_menu)

window.mainloop()