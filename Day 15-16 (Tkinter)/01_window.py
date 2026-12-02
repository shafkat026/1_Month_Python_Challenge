import tkinter as tk

window = tk.Tk()
window.title("window title")
window.geometry("1000x600")

label = tk.Label(window, text="Habit Tracker", font=("Rajdhani", 24), fg="white", bg="black")
label.pack(padx=20, pady=10)

label2 = tk.Label(window, text="Hello there!", font=("Inter", 18), fg="white", bg="gray", padx=20, pady=20)
label2.pack()


if __name__ == "__main__":
    window.mainloop()