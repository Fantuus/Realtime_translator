import requests
import time

a = time.time()

IAM_TOKEN = "t1.9euelZrLnJCXkpKdjY_KkZmTjsickO3rnpWayo6SzJOemcyYx5TNlJGJy4rl8_c_fXVR-e8WWw08_d3z938rc1H57xZbDTz9zef1656VmpPHj5aem8aSmY6WlJqKyJee7_zF656VmpPHj5aem8aSmY6WlJqKyJee.lI3h_fn8pL_kc2mF8RTqI0dXQ1pmqjNpr13BoNI_a7S2-jLxK-Oe-TXko-mRZk12S8T1fP0HQLViZgWDeinsDA"
folder_id = 'b1gf24jc852vuk865bh4'
target_language = 'ru'
texts = ["finally"]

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
    json = body,
    headers = headers
)

print(response.text)

st = response.text.find('"text": ') + len('"text": "')
fin = response.text.find('",\n   "detec')
print(response.text[st:fin])
print(time.time()-a)