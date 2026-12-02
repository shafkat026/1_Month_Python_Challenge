import tkinter as tk

window = tk.Tk()
window.geometry("800x1000")

size = tk.StringVar(value="Medium")

def show():
    label.config(text=f"You selected: {size.get()}")

for name in ["Small", "Medium", "Large"]:
    rb = tk.Radiobutton(window, text=name,
                        variable=size,
                        value=name)
    rb.pack(anchor="w", padx=20)

button = tk.Button(window, text="Show",
                    command=show)
button.pack(pady=10)

label = tk.Label(window)
label.pack(pady=10)

window.mainloop()