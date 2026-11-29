from translator_online.Config.data import IAM_TOKEN, folder_id
import json
import requests
import re
from googletrans import Translator
from deep_translator import MyMemoryTranslator, PonsTranslator

def from_recognized_text_to_json(file_path, x):
    file_path = 'output.json'
    with open(file_path, "rb") as file:
        file_content = file.read()
        # Преобразовываем JSON-строку в словарь
        try:
            data = json.loads(file_content)
            # data["result"]["textAnnotation"]["fullText"] - Полный текст
            # data['result']['textAnnotation']['blocks'][-1]['lines'][0]['text']  - Текст нижней строки
            text_value = only_one_word(data, x)
        except UnicodeDecodeError:
            text_value = "Ошибка распознования  "
        return text_value


def only_one_word(data, x):
    ind_res = -1
    words_in_line = []
    try:
        for i in data['result']['textAnnotation']['blocks'][-1]['lines'][0]['words']:
            x_new = i["boundingBox"]['vertices'][0]['x']
            word_new = i["text"]
            if int(x_new) < x:
                ind_res += 1
            words_in_line.append([x_new, word_new])
        if ind_res == -1:
            ind_res = 0
        return words_in_line[ind_res][1]
    except IndexError:
        return "Ошибка распознования  "

def translate_text(text):
    if text == "":
        return "Ошибка распознования  "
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
    dict_after_translate = json.loads(response.text)
    text = dict_after_translate['translations'][0]['text']
    return text



def only_lower_english(input_string):
    clear_string = re.sub(r'[^a-z ]', '', input_string.lower())
    clear_string = clear_string.strip()
    return clear_string

def translate_en_to_ru_free(text: str) -> str:
    translator = Translator()
    result = translator.translate(text, src='en', dest='ru')
    return result.text

# def translate_en_to_ru_free(text: str) -> str:
#     translator = MyMemoryTranslator(source='en-US', target='ru-RU')
#     result = translator.translate(text)
#     return result.strip(':;,.!? ').lower()

# def translate_en_to_ru_free(text: str) -> str:
#     try:
#         translator = MyMemoryTranslator(source='en-US', target='ru-RU')
#         result = translator.translate(text).strip(' .,!?').lower()
#         if result == text:
#             raise ValueError("MyMemory вернул исходный текст")
#         return result
#
#     except (requests.exceptions.ReadTimeout, requests.exceptions.ConnectionError, ValueError) as e:
#         print(f"⚠️ MyMemory не справился ({type(e).__name__}), переключаюсь на Pons...")
#         try:
#             pons_translator = PonsTranslator(source='en', target='ru')
#             result = pons_translator.translate(text)
#             return result #.strip(' .,!?').lower()
#
#         except Exception as fallback_error:
#             print(f"❌ Все онлайн-переводчики недоступны")
#             # raise fallback_error
#
