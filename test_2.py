import tkinter as tk
import asyncio
class Window():
    def show_text_in_window(self):
        text = 'Привет Мир'
        root = tk.Tk()
        font = ("Helvetica", 20)
        label = tk.Label(root, text=text, font=font)
        label.pack()
        self.label = label
        root.attributes("-topmost", True)
        root.mainloop()

    def update_text_in_window(self, text):
        self.label.config(text=text)

def print_letters():
    for i in range(100000):
        print(i)

