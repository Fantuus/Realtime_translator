from Config.data import IAM_TOKEN, folder_id
import json
import requests

def from_recognized_text_to_json(file_path):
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