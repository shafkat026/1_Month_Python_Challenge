import tkinter as tk

window = tk.Tk()
window.geometry("800x1000")

agree = tk.BooleanVar()

def show_agreement():
    if agree.get():
        label.config(text="<3")
    else :
        label.config(text="Please")

label = tk.Label(window, text="Let's Go on a Tour", font=("Inter", 18))
label.pack(pady=10)

check = tk.Checkbutton(window,
                        text="I agree",
                        variable=agree)
check.pack(pady=10)

button = tk.Button(window, text="Submit", command=show_agreement)
button.pack(pady=10)

label2 =tk.Label(window)
label2.pack(pady=10)

window.mainloop()