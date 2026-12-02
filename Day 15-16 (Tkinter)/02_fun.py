import tkinter as tk
import random

window = tk.Tk()
window.geometry("800x1000")

# Allow rows and columns to expand and center content
window.columnconfigure(0, weight=1)
window.columnconfigure(1, weight=1)


agree_messages = [
    "<3",
    "Yay! Pack your bags!",
    "Best decision ever!",
    "Let's gooo!",
    "I knew you'd say yes!",
    "Tour mode: ACTIVATED",
    "10/10 choice!",
    "See you on the road!",
    "You won't regret this!",
    "On our way!",
    "That's the spirit!",
    "Adventure mode: ON",
    "Best answer possible!",
]

disagree_messages = [
    "Please",
    "Are you sure? Think again!",
    "Wrong button, try the other one",
    "Error 404: 'Disagree' not accepted",
    "Button temporarily out of order",
    "Try clicking the left one instead",
    "Nope, not taking that for an answer",
    "Are you bluffing?",
    "One more chance to change your mind",
    "Disagree is currently on strike",
    "Don't leave me hanging!",
    "Say yes and I'll bring snacks",
    "Plot twist: click Agree",
    "Still waiting on a yes...",
    "Nice try, ask me again",
]

agree = tk.BooleanVar(value=False)

def on_agree():
    agree.set(True)
    show_agreement()


def on_disagree():
    agree.set(False)
    show_agreement()


def show_agreement():
    if agree.get():
        label2.config(text=random.choice(agree_messages))
    else:
        label2.config(text=random.choice(disagree_messages))


label = tk.Label(window, text="Let's Go on a Tour", font=("Inter", 18), pady=30)
label.grid(row=0, column=0, columnspan=2, sticky="ew")

button = tk.Button(window, text="Agree", command=on_agree)
button.grid(pady=10, padx=10, row=2, column=0, sticky="e")

button2 = tk.Button(window, text="Disagree", command=on_disagree)
button2.grid(pady=10, padx=10, row=2, column=1, sticky="w")

label2 = tk.Label(window, font=("Inter", 14))
label2.grid(pady=10, row=3, column=0, columnspan=2, sticky="n")

window.mainloop()