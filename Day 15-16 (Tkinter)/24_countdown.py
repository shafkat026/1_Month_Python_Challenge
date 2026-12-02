import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

count = 10

def countdown():
  global count
  label.config(text=count)
  if count > 0:
    count -= 1
    window.after(1000, countdown)

label = tk.Label(window,
                 font=("Arial", 32))
label.pack(pady=20)

countdown()

window.mainloop()