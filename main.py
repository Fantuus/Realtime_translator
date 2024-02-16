import pyautogui
import time
from pynput import keyboard
import tkinter as tk
import base64
import requests
import json
from Routes.Text_recognition import OCR
from Routes.Text_processing_and_translation import from_recognized_text_to_json, translate_text
from Routes.Display_translation import show_text_in_window


def on_press(key):
    if key == keyboard.Key.f2:
        x, y = pyautogui.position()
        file_path = 'my_screenshot.png'
        im2 = pyautogui.screenshot(file_path, region=(x - 80, y - 25, 160, 25))

        file_json_output_path = OCR(file_path)
        print('\nfile_json_output_path:  ', file_json_output_path)

        translated_text_full = from_recognized_text_to_json(file_json_output_path)
        print('\ntranslated_text_full:  ',translated_text_full )

        translated_text = translate_text(translated_text_full)
        print('\ntranslated_text:  ',translated_text )

        show_text_in_window(translated_text)
        # show_text_in_window(translated_text_full)





with keyboard.Listener(on_press=on_press) as listener:
    listener.join()

# ...or, in a non-blocking fashion:
listener = keyboard.Listener(
    on_press=on_press,
    on_release=on_release)
listener.start()
