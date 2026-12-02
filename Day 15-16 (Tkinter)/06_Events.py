import tkinter as tk

window = tk.Tk()
window.geometry("1000x600")

def greet(event):
    name = entry.get()
    label.config(text=f"Hello, {name}!")

entry = tk.Entry(window)
entry.pack(pady=10)
entry.bind("<Return>", greet) 
#"<Return>" is the event for the Enter key
#binds the enter key to the function greet    

label = tk.Label(window)
label.pack(pady=10)

window.mainloop()