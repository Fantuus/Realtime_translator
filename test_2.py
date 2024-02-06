import pyautogui
import time
from pynput import keyboard
import tkinter as tk



def on_press(key):
    print()
    a = time.time()
    if key == keyboard.Key.f2:
        x, y = pyautogui.position()
        im2 = pyautogui.screenshot('my_screenshot.png',region=(x - 80, y - 25, 160, 25))
        print(time.time() - a, 10)

        root = tk.Tk()
        font = ("Helvetica", 20)
        label = tk.Label(root, text="Мое окно на переднем плане", font=font)
        label.pack()
        root.attributes("-topmost", True)
        root.after(3000, root.destroy)
        print(time.time() - a)
        root.mainloop()


with keyboard.Listener(on_press=on_press) as listener:
    listener.join()

# ...or, in a non-blocking fashion:
listener = keyboard.Listener(
    on_press=on_press,
    on_release=on_release)
listener.start()