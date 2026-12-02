import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Window Title")
window.geometry("1000x600")

def say_hello():
    name = entry.get() #returns the text in the text field, as a string
    label.config(text=f"Hello, {name}!")
    entry.delete(0, tk.END) #remove the text from the text field
                            #0 means number of char left

def square():
  number = int(entry2.get())
  label2.config(text=number **2)

name_label = tk.Label(window, text="Enter your name:")
name_label.pack()
entry = tk.Entry(window)
entry.pack()

number_label = tk.Label(window, text="Enter a number:")
number_label.pack()
entry2 = tk.Entry(window)
entry2.pack()

button = tk.Button(window, text="greet", command=say_hello)
button.pack()

label = tk.Label(window)
label.pack()


button2 = tk.Button(window, text="Square", command=square)
button2.pack()

label2 = tk.Label(window)
label2.pack()


if __name__ == "__main__":
    window.mainloop()