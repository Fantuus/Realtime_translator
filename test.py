import pyautogui
import time
from pynput import keyboard
import base64
import requests
import json
import tkinter as tk
from PIL import Image, ImageTk
import asyncio

# Ваш IAM-токен
IAM_TOKEN = "t1.9euelZqdnMfJys-dls-Sx5fGmJyVl-3rnpWayo6SzJOemcyYx5TNlJGJy4rl8_cIGGtR-e8MG04Q_t3z90hGaFH57wwbThD-zef1656VmpCZk4ySkpyJk5KPjpudk5SY7_zF656VmpCZk4ySkpyJk5KPjpudk5SY.LyjMEAzlmjJZ2CvvDCBP00KWeD7ucqSKc6DKzWyhuZgJWL1FkbRDGPCxk97I9M8EPfcRSBOqYrhbbmsLtS3zAA"

# Ваш идентификатор каталога
folder_id = 'b1gf24jc852vuk865bh4'




async def main():
    # Создание главного окна
    root = tk.Tk()
    root.title("Image Viewer")

    # Загрузка изображения
    image = Image.open("my_screenshot.png")  # Замените на путь к вашему изображению
    tk_image = ImageTk.PhotoImage(image)

    # Создание виджета Label для отображения изображения
    label = tk.Label(root, image=tk_image)
    label.pack()

    # Запуск главного цикла
    root.mainloop()


async def on_press(key):
    if key == keyboard.Key.f2:
        x, y = pyautogui.position()
        file_path = 'my_screenshot.png'
        im2 = pyautogui.screenshot(file_path, region=(x - 80, y - 25, 160, 25))

        await main()
        # show_text_in_window(translated_text_full)




async def go():
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

    # ...or, in a non-blocking fashion:
    listener = keyboard.Listener(
        on_press=on_press,
        on_release=on_release)
    listener.start()

asyncio.run(go)