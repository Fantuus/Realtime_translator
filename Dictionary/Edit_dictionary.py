import json

# file_path = 'En-Ru_dictionary.json'
def load_dictionary(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return json.load(file)

def save_dictionary(dictionary, file_path):
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(dictionary, file, ensure_ascii=False)



def add_pair_words(key, value, file_path):
    en_ru_dict = load_dictionary(file_path)
    en_ru_dict[key] = value
    save_dictionary(en_ru_dict, file_path)


def del_pair_words(key, file_path):
    en_ru_dict = load_dictionary(file_path)
    if key in en_ru_dict:
        en_ru_dict.pop(key)
    save_dictionary(en_ru_dict, file_path)


def print_en_ru_dict(file_path):
    en_ru_dict = load_dictionary()
    print()
    for key, val in en_ru_dict.items():
        print(key, val)
    print()

def already_translated_before(key, file_path):
    en_ru_dict = load_dictionary(file_path)
    if key in en_ru_dict:
        return en_ru_dict[key]
    else:
        return None