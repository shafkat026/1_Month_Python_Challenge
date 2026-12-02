import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

def move_right(event):
  canvas.move(ball, 10, 0)

def move_left(event):
  canvas.move(ball, -10,0)

canvas = tk.Canvas(window, bg="white",
                   width=280, height=180)
canvas.pack(pady=10)
ball = canvas.create_oval(20, 70, 60, 110,
                          fill="red")

window.bind("<Right>", move_right)
window.bind("<Left>", move_left)

window.mainloop()