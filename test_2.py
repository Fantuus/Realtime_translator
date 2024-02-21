import json

file_path = 'En-Ru_dictionary.json'
with open(file_path, 'r', encoding='utf-8') as file:
    a = json.load(file)
print(a)
a["boow"] = "лук5"
print(a)
with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(a, f,ensure_ascii=False)


# {"hello" :  "привет", "cat" :  "кот"}