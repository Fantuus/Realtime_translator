import tkinter as tk
from PIL import Image, ImageTk


root = tk.Tk()
img = Image.open("my_screenshot.png")
cropped_img = img.crop((10, 10, 100, 20))
tk_img = ImageTk.PhotoImage(cropped_img)
label = tk.Label(root, image=tk_img)
label.pack()
root.mainloop()
