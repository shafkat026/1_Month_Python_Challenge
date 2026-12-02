import tkinter as tk
import time

window = tk.Tk()
window.geometry("300x200")

def tick():
  now = time.strftime("%H:%M:%S")
  label.config(text=now)
  window.after(1000, tick)

label = tk.Label(window,
                 font=("Arial", 32))
label.pack(pady=20)

tick()

window.mainloop()