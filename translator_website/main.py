from flask import Flask, render_template, request, redirect, url_for
from translator_online.Dictionary.Edit_dictionary import load_dictionary, add_pair_words, del_pair_words
from translator_online.Routes.Text_processing_and_translation import translate_text
from translator_online.Routes.Text_processing_and_translation import only_lower_english
from test import Training
import random

file_path_chararter = '../translator_online/Config/window_characteristics.json'
file_path_screen = '../translator_online/my_screenshot.png'
file_path_dictionary = '../translator_online/Dictionary/En-Ru_dictionary.json'

app = Flask(__name__)
show_now = None
train = Training()

@app.route('/')
def index():
    train.is_training = False
    train.ready = 0
    dictionary = load_dictionary(file_path_dictionary)
    len_dict = len(dictionary)
    return render_template('example.html', dictionary=dictionary, len_dict=len_dict)
    # return render_template('one.html')


@app.route('/preparation_for_training')
def preparation_for_training():
    dictionary = load_dictionary(file_path_dictionary)
    len_dict = len(dictionary)
    print(len_dict)
    if len_dict == 0:
        return render_template('zero_pair_for_start_train.html')
    else:
        train.form_queue(len_dict)
    return render_template('from_preparation_to_training.html')



@app.route('/training', methods=['POST', 'GET'])
def training():
    if request.method == 'GET':
        print(train.ready, train.count_pairs)
        if train.ready == train.count_pairs:
            return render_template('training_completed.html', num=train.ready)
        if train.is_training == False:
            train.first_show()
        return render_template('test.html', show_now=train.show_now, ready=train.ready)

    elif request.method == 'POST':
        data = request.get_json()
        if data['del_ind'][0] == data['del_ind'][1]:
            del_ind = int(data['del_ind'][0])
            train.display_new_pair(del_ind)
        return render_template('test.html', show_now=train.show_now, ready=train.ready)


@app.route('/training_completed')
def training_completed():
    train.is_training = False
    train.ready = 0
    dictionary = load_dictionary(file_path_dictionary)
    len_dict = len(dictionary)
    return render_template('example.html', dictionary=dictionary, len_dict=len_dict)
    # return render_template('one.html')

@app.route('/process_form', methods=['POST'])
def process_form():
    add_word_en = request.form.get('add_word')
    delete_word_en = request.form.get('delete_word')
    action = request.form.get('action')
    print_add = ''
    print_del = ''

    if action == 'add':
        add_word_en = only_lower_english(add_word_en)
        if add_word_en == "":
            print_add = "Некорректный ввод"
        else:
            translated_word = translate_text(add_word_en)
            add_pair_words(add_word_en, translated_word, file_path_dictionary)
            print_add = f'Добавлено: {add_word_en} - {translated_word}'
        print(print_add)

    elif action == 'delete':
        dictionary = load_dictionary(file_path_dictionary)
        if delete_word_en in dictionary:
            del_pair_words(delete_word_en, file_path_dictionary)
            print_del = f'Удалено: {delete_word_en} - {dictionary[delete_word_en]}'
        else:
            print_del = "Не найдено"
        print(print_del)


    dictionary = load_dictionary(file_path_dictionary)
    len_dict = len(dictionary)
    return render_template('example.html', dictionary=dictionary, len_dict=len_dict)

if __name__ == '__main__':
    app.run(debug=True)




