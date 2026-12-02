import tkinter as tk

window = tk.Tk()
window.geometry("800x1000")

agree = tk.BooleanVar()

label = tk.Label(window, text="Let's Go on a Tour", font=("Inter", 18))
label.pack(pady=10)

check = tk.Checkbutton(window,
                        text="I agree to the terms and conditions",
                        variable=agree)
check.pack(pady=10)

window.mainloop()