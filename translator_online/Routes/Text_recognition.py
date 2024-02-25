import base64
import requests
import json
from translator_online.Config.data import IAM_TOKEN, folder_id
from flask import current_app

def some_function(app):
    with app.app_context():
        app.logger.info('logger is work')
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