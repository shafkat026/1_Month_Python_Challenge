import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

def draw_dot(event):
  x, y = event.x, event.y
  canvas.create_oval(x-2, y-2, x+2, y+2,
                     fill="red")

start_point = None

def draw_line(event):
  global start_point

  if start_point is None:
    start_point = (event.x, event.y)
  else:
    x1, y1 = start_point
    x2, y2 = event.x, event.y
    canvas.create_line(x1, y1, x2, y2,
                       fill="blue")
    start_point = None

canvas = tk.Canvas(window, bg="white",
                   width=280, height=180)
canvas.pack(pady=10)
canvas.bind("<Button-1>", draw_dot)
canvas.bind("<Button-3>", draw_line)

window.mainloop()