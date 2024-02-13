import pyautogui
import time
from pynput import keyboard
import tkinter as tk
import base64
import requests
import json

# Ваш IAM-токен
IAM_TOKEN = "t1.9euelZqdnMfJys-dls-Sx5fGmJyVl-3rnpWayo6SzJOemcyYx5TNlJGJy4rl8_cIGGtR-e8MG04Q_t3z90hGaFH57wwbThD-zef1656VmpCZk4ySkpyJk5KPjpudk5SY7_zF656VmpCZk4ySkpyJk5KPjpudk5SY.LyjMEAzlmjJZ2CvvDCBP00KWeD7ucqSKc6DKzWyhuZgJWL1FkbRDGPCxk97I9M8EPfcRSBOqYrhbbmsLtS3zAA"

# Ваш идентификатор каталога
folder_id = 'b1gf24jc852vuk865bh4'

def encode_file(file_path):
    with open(file_path, "rb") as file:
        file_content = file.read()
        return base64.b64encode(file_content).decode("utf-8")


def OCR(file_path):
    encoded_image = encode_file(file_path)

    # Создаем содержимое для body.json
    body_content = {
        "mimeType": "PNG",
        "languageCodes": ["*"],
        "model": "page",
        "content": encoded_image,
    }

    # Записываем содержимое в body.json
    with open("body.json", "w") as body_file:
        json.dump(body_content, body_file)



    # Адрес для отправки запроса
    url = f"https://ocr.api.cloud.yandex.net/ocr/v1/recognizeText"

    # Заголовки запроса
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {IAM_TOKEN}",
        "x-folder-id": folder_id,
        "x-data-logging-enabled": "true",
    }

    # Отправка запроса
    response = requests.post(url, json=body_content, headers=headers)
    # Записываем ответ в output.json
    file_output_path = "output.json"
    with open(file_output_path, "w") as output_file:
        output_file.write(response.text)
    return file_output_path


def text_from_json(file_path):
    file_path = 'output.json'
    with open(file_path, "rb") as file:
        file_content = file.read()
        # Преобразовываем JSON-строку в словарь
        try:
            data = json.loads(file_content)
            full_text_value = data["result"]["textAnnotation"]["fullText"]
        except UnicodeDecodeError:
            full_text_value = "Ошибка распознования  "
        print(full_text_value)
        return full_text_value


def translate_text(text):
    target_language = 'ru'
    texts = [text]

    body = {
        "targetLanguageCode": target_language,
        "texts": texts,
        "folderId": folder_id,
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer {0}".format(IAM_TOKEN)
    }

    response = requests.post('https://translate.api.cloud.yandex.net/translate/v2/translate',
                             json=body,
                             headers=headers
                             )

    print(response.text)

    st = response.text.find('"text": ') + len('"text": "')
    fin = response.text.find('",\n   "detec') - 2
    print(response.text[st:fin])
    return response.text[st:fin]


def show_text_in_window(text):
    root = tk.Tk()
    font = ("Helvetica", 20)
    label = tk.Label(root, text=text, font=font)
    label.pack()
    root.attributes("-topmost", True)
    root.after(3000, root.destroy)
    root.mainloop()







def on_press(key):
    if key == keyboard.Key.f2:
        x, y = pyautogui.position()
        file_path = 'my_screenshot.png'
        im2 = pyautogui.screenshot(file_path, region=(x - 80, y - 25, 160, 25))

        file_json_output_path = OCR(file_path)
        print('\nfile_json_output_path:  ', file_json_output_path)

        translated_text_full = text_from_json(file_json_output_path)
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
