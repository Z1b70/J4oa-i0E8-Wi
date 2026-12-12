import itertools
import tkinter as tk
COLOURS = ["red", "yellow", "green", "cyan", "blue", "magenta"]
root = tk.Tk()
root.attributes("-fullscreen", True)
label = tk.Label(root, text="HAHAHAHA YOU GOT HACKED IDIOT", font=("Arial", 20), fg="black")
label.pack(expand=True, fill="both")
colour_cycle = itertools.cycle(COLOURS)
def flash():
    label.config(bg=next(colour_cycle))
    root.after(50, flash)
def close(event):
    root.destroy()
root.bind("<Escape>", close)
flash()
root.focus_force()
root.mainloop()
