from flask import Flask, render_template, request
from translator_online.Dictionary.Edit_dictionary import load_dictionary, add_pair_words, del_pair_words
from translator_online.Routes.Text_processing_and_translation import translate_text
from translator_online.Routes.Text_processing_and_translation import only_lower_english

file_path_chararter = '../translator_online/Config/window_characteristics.json'
file_path_screen = '../translator_online/my_screenshot.png'
file_path_dictionary = '../translator_online/Dictionary/En-Ru_dictionary.json'

app = Flask(__name__)

@app.route('/')
def index():
    dictionary = load_dictionary(file_path_dictionary)
    return render_template('example.html', dictionary=dictionary)

@app.route('/process_form', methods=['POST'])
def process_form():
    add_word_en = request.form.get('add_word')
    delete_word_en = request.form.get('delete_word')
    action = request.form.get('action')

    if action == 'add':
        add_word_en = only_lower_english(add_word_en)
        if add_word_en == "":
            print("Некорректный ввод")
        else:
            translated_word = translate_text(add_word_en)
            add_pair_words(add_word_en, translated_word, file_path_dictionary)
            print(f'Добавлено: {add_word_en} - {translated_word}')

    elif action == 'delete':
        dictionary = load_dictionary(file_path_dictionary)
        if delete_word_en in dictionary:
            del_pair_words(delete_word_en, file_path_dictionary)
            print(f'Удалено: {delete_word_en} - {dictionary[delete_word_en]}')
        else:
            print("Не найдено")

    dictionary = load_dictionary(file_path_dictionary)
    return render_template('example.html', dictionary=dictionary)

if __name__ == '__main__':
    app.run(debug=True)
