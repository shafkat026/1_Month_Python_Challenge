import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

def count():
  text = text_box.get("1.0", tk.END)
  words = len(text.split())
  num_chars = len(text) - 1
  label.config(text=f"Number of characters: {num_chars}, Words: {words}")

def delete():
  text_box.delete("1.0", tk.END)
  label.config(text="Number of characters: 0, Words: 0")

text_box = tk.Text(window, width=30,
                   height=5)
        #number of characters per line
text_box.grid()

text_box.insert("1.0", "Line 1\nLine 2")
#"1.0" is a position in the text: line 1, character 0


button = tk.Button(window, text="Count",
                   command=count)
button.grid(row=1, column=0, padx=10, pady=10, sticky="ew")

button2 = tk.Button(window, text="Clear", command=delete)
button2.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

label = tk.Label(window, text="Number of characters: 0, Words: 0")
label.grid()

window.mainloop()