import requests
import time

a = time.time()

IAM_TOKEN = "t1.9euelZrIlYyejZmJyJSdy5HMlc2Ziu3rnpWayo6SzJOemcyYx5TNlJGJy4rl9PcbLHpR-e8fSx213fT3W1p3UfnvH0sdtc3n9euelZqci5rHk5uels_IlpqSlIyPyO_8xeuelZqci5rHk5uels_IlpqSlIyPyA.4QnYiNqXJ4Nsm1LXzipuxEMqGvtq7dlMlkIGPhUWgW7033qciBUI7y9smHf_VP91RnuqcyfEyas55RVc_vXGCg"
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