import pyautogui
import time
from pynput import keyboard
import tkinter as tk
import base64
import requests
import json
from flask import Flask
import threading
from Routes.Text_recognition import OCR
from Routes.Text_processing_and_translation import from_recognized_text_to_json, translate_text
from Routes.Display_translation import show_text_in_window
from Config.data import recognition_width, recognition_height
from Dictionary.Edit_dictionary import add_pair_words, del_pair_words, print_en_ru_dict, already_translated_before


file_path_screen = 'my_screenshot.png'
file_path_dictionary = 'Dictionary/En-Ru_dictionary.json'

app = Flask(__name__)

@app.route('/')
def index():
    return 'Привет, мир!'


def on_press(key):
    if key == keyboard.Key.f4:
        from Calibration import Manual_calibration
    if key == keyboard.Key.f2:
        x, y = pyautogui.position()
        # im2 = pyautogui.screenshot(file_path, region=(x - 80, y - 25, 160, 25))
        im2 = pyautogui.screenshot(file_path_screen, region=(x - recognition_width//2, y - recognition_height, recognition_width, recognition_height))

        app.logger.info('Начинается распознование текста')
        file_json_output_path = OCR(file_path_screen)
        print('\nfile_json_output_path:  ', file_json_output_path)


        app.logger.info('Начинается обработка всего распознанного теста')
        text_value = from_recognized_text_to_json(file_json_output_path, x - (x - recognition_width//2))
        print('\ntext_value:  ',text_value )

        translated_text = already_translated_before(text_value, file_path_dictionary)
        if translated_text == None:
            app.logger.info('Начинается перевод')
            translated_text = translate_text(text_value)
            print('\ntranslated_text:  ',translated_text )
        else:
            app.logger.info('Слово найдено в базе словаря')
            print('\ntranslated_text:  ', translated_text)

        app.logger.info('Начинается вывод перевода на экран')
        show_text_in_window(translated_text)

        if text_value != "Ошибка распознования  ":
            add_pair_words(text_value, translated_text, file_path_dictionary)

        # show_text_in_window(translated_text_full)


def run_flask():
    app.run(debug=True)




if __name__ == '__main__':
    # Flask запускается в главном потоке
    app_thread = threading.Thread(target=run_flask)
    app_thread.start()

    # Обработка клавиатурных событий в дополнительном потоке
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()
