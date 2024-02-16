import json

file_path = 'output.json'
with open(file_path, "rb") as file:
    file_content = file.read()
    # Преобразовываем JSON-строку в словарь
    try:
        data = json.loads(file_content)
        # data['result']['textAnnotation']['blocks'][-1]['lines'][0]['text']  - Текст нижней строки
        x = 200
        ind_res = -1

        words_in_line = []
        for i in data['result']['textAnnotation']['blocks'][-1]['lines'][0]['words']:
            x_new = i["boundingBox"]['vertices'][0]['x']
            word_new = i["text"]
            if int(x_new) < x:
                ind_res += 1
            words_in_line.append([x_new, word_new])
            print(words_in_line[-1])
        print()
        print(words_in_line[ind_res][1])
        full_text_value = data["result"]["textAnnotation"]["fullText"]
    except UnicodeDecodeError:
        full_text_value = "Ошибка распознования  "
    print(full_text_value)





 #
 # [{"boundingBox":{"vertices":[{"x":"90","y":"30"},{"x":"90","y":"42"},{"x":"132","y":"42"},{"x":"132","y":"30"}]},    "text":"Python",
 #  {"boundingBox":{"vertices":[{"x":"136","y":"30"},{"x":"136","y":"42"},{"x":"180","y":"42"},{"x":"180","y":"30"}]},"text":"Backend",
 #  {"boundingBox":{"vertices":[{"x":"185","y":"30"},{"x":"185","y":"42"},{"x":"224","y":"42"},{"x":"224","y":"30"}]},"text":"Yandex",
 #  {"boundingBox":{"vertices":[{"x":"229","y":"30"},{"x":"229","y":"42"},{"x":"255","y":"42"},{"x":"255","y":"30"}]},"text":"Prep",}]
 #
