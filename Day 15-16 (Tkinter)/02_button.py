import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Window Title")
window.geometry("1000x600")


def say_hello():
  label2.config(text="Hello!")


count = 0
def counter():
  global count
  count +=1
  label4.config(text=count)

label1 =tk.Label(window, text=("click the button below to say hello!"), font=("Inter", 12))
label1.pack(pady=10)

button = tk.Button(window, text="Click me",
                   command=say_hello)
button.pack()
label2 = tk.Label(window)
label2.pack()




label3 = tk.Label(window, text=("click the button below to count!"), font=("Inter", 12))
label3.pack(pady=10)
button2 = tk.Button(window, text="Click me to count",
                   command=counter)
button2.pack()
label4 = tk.Label(window)
label4.pack()


button3 = tk.Button(window, text="Quit", command=window.destroy)
button3.pack()

if __name__ == "__main__":
    window.mainloop()