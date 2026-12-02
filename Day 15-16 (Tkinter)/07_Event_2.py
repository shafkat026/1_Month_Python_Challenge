import tkinter as tk

window = tk.Tk()
window.geometry("1000x600")

def show_key(event):
    label.config(text=f"You pressed: {event.keysym}") 

window.bind("<Key>", show_key)
label = tk.Label(window, 
                 text="Press any key on your keyboard", 
                 font=("Inter", 18))
label.pack(pady=10)

window.mainloop()