import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

def time_up():
  label.config(text="Time is up!")

label = tk.Label(window, text="Wait...",
                 font=("Arial", 24))
label.pack(pady=20)

window.after(2000, time_up) 
#2000 milliseconds = 2 seconds

window.mainloop()