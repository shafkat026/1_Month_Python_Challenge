import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

canvas = tk.Canvas(window, bg="white",
                   width=280, height=180)
canvas.pack(pady=10)

canvas.create_line(20, 20, 260, 160)

canvas.create_rectangle(20, 30, 120, 130,
                        fill="#04AA6D")
canvas.create_oval(160, 30, 260, 130,
                   fill="yellow")

canvas.create_text(140, 90, text="Hello!",
                   font=("Arial", 24))

window.mainloop()