import tkinter as tk
from PIL import Image, ImageTk
from pynput import keyboard
import pyautogui

def update_image(dx, dy, dwidth, dheight):
    img = Image.open(path_file)
    global x, y, width, height
    x += dx
    width += dwidth
    y += dy
    height += dheight
    cropped_img = img.crop((x, y, x + width, y + height))
    tk_img = ImageTk.PhotoImage(cropped_img)
    label.configure(image=tk_img)
    label.image = tk_img


def on_press(key):
    if key == keyboard.Key.right:
        print('r')
        update_image(0,0, 1, 0)
    if key == keyboard.Key.down:
        print('d')
        update_image(0,0, 0, 1)
    if key == keyboard.Key.left:
        print('l')
        update_image(-1, 0, 0,0)
    if key == keyboard.Key.up:
        print('u')
        update_image(0, -1, 0,0)



listener = keyboard.Listener(
    on_press=on_press)
listener.start()

x, y = pyautogui.position()
path_file = '../my_screenshot.png'
im2 = pyautogui.screenshot(path_file)

# Создаем корневое окно
root = tk.Tk()
width, height = 100, 25
x -= width//2
y -= height//2


img = Image.open(path_file)
cropped_img = img.crop((x, y, x + width, y + height))
tk_img = ImageTk.PhotoImage(cropped_img)

label = tk.Label(root, image=tk_img)
label.pack()
root.attributes("-topmost", True)
root.mainloop()