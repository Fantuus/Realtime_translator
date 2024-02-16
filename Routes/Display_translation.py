import tkinter as tk

def show_text_in_window(text):
    root = tk.Tk()
    font = ("Helvetica", 20)
    label = tk.Label(root, text=text, font=font)
    label.pack()
    root.attributes("-topmost", True)
    root.after(3000, root.destroy)
    root.mainloop()

