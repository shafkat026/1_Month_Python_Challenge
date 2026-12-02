import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

fruits = ["Apple", "Banana", "Cherry"]

def show():
  selected = listbox.curselection()
  if selected:
    choice = listbox.get(selected[0])
    label.config(text=choice)

def delete():
  selected =listbox.curselection()
  if selected:
    listbox.delete(selected[0])
    label.config(text="Deleted")
    

listbox = tk.Listbox(window, height=2)
listbox.grid(row=0, column=1, columnspan=2,
             padx=10, pady=10, sticky="ew")
for fruit in fruits:
  listbox.insert(tk.END, fruit)

button = tk.Button(window, text="Show",
                   command=show)
button.grid(row=1, column=1, 
            padx=10, pady=10, sticky="ew")

button2 = tk.Button(window, text="Delete",
                    command=delete)
button2.grid(row=1, column=2, 
             padx=10, pady=10, sticky="ew")

label = tk.Label(window)
label.grid(row=2, column=1, columnspan=2, 
           padx=10, pady=10, sticky="ew")


window.mainloop()