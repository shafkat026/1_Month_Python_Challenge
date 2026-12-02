import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

listbox = tk.Listbox(window)
listbox.pack()

listbox.insert(tk.END, "Apple")
listbox.insert(tk.END, "Banana")
listbox.insert(tk.END, "Cherry")
#tk.END means "at the end"

window.mainloop()