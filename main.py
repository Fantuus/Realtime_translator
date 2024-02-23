import pyautogui
import time
from pynput import keyboard, mouse
import tkinter as tk
import base64
import requests
import json
from flask import Flask
import threading
from Routes.all_in_one_by_press_tratslate import translate
from Routes.all_in_one_by_scroll import change_word_by_scroll
from Config.data import recognition_width, recognition_height
from Dictionary.Edit_dictionary import add_pair_words, del_pair_words, print_en_ru_dict, already_translated_before
from Routes.Display_translation import Window, destroy_window
from Calibration.Manual_calibration import Calibrat
from Config.Edit_window_characteristics import auto_calibration

file_path_chararter = 'Config/window_characteristics.json'
file_path_screen = 'my_screenshot.png'
file_path_dictionary = 'Dictionary/En-Ru_dictionary.json'

app = Flask(__name__)

@app.route('/')
def index():
    return 'Привет, мир!'


def on_press(key):
    if key == keyboard.Key.f3:
        thread_auto_calibration = threading.Thread(target=auto_calibration, args=(app, file_path_chararter,), kwargs={'forcibly': True})
        thread_auto_calibration.start()
    if key == keyboard.Key.f4:
        thread_calibration = threading.Thread(target=calibra.calibration, args=(app,))
        thread_calibration.start()
    if key == keyboard.Key.f2:
        thread_translate = threading.Thread(target=translate, args=(app, file_path_chararter, file_path_screen, file_path_dictionary, wind,))
        thread_translate.start()



def on_click(x, y, button, pressed):
    if button == mouse.Button.middle and pressed:
        # destroy_window(wind)
        thread_destroy = threading.Thread(target=destroy_window, args=(wind,))
        thread_destroy.start()
def on_scroll(x, y, dx, dy):
    thread_scroll = threading.Thread(target=change_word_by_scroll, args=(app, file_path_dictionary, wind, dy,))
    thread_scroll.start()



def run_flask():
    app.run(debug=True)

def run_listner_keyboard():
    # Обработка клавиатурных событий в основном потоке
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()
def run_listner_mouse():
    with mouse.Listener(on_click=on_click, on_scroll=on_scroll) as listener:
        listener.join()


if __name__ == '__main__':
    wind = Window(file_path_chararter)
    calibra = Calibrat(file_path_chararter, file_path_screen)
    # Flask запускается в отдельном потоке
    thread_app = threading.Thread(target=run_flask)
    thread_app.start()

    thread_keyboard = threading.Thread(target=run_listner_keyboard)
    thread_keyboard.start()

    thread_mouse = threading.Thread(target=run_listner_mouse)
    thread_mouse.start()
