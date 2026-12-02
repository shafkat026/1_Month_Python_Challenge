import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.geometry("300x200")

progress = 0

def grow():
  global progress
  if progress < 100:
    progress += 10
    bar.config(value=progress)
    window.after(500, grow)

bar = ttk.Progressbar(window, length=200)
bar.pack(pady=20)

grow()

window.mainloop()