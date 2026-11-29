from flask import Blueprint, render_template, request, current_app
from translator_website.data import file_path_dictionary    #from main
from translator_website.for_training import train           #from main
from translator_online.Dictionary.Edit_dictionary import load_dictionary, add_pair_words, del_pair_words
from translator_online.Routes.Text_processing_and_translation import translate_text, translate_en_to_ru_free
from translator_online.Routes.Text_processing_and_translation import only_lower_english


index_blueprint = Blueprint("index", __name__)

@index_blueprint.route('/', methods=['GET', 'POST'])
def index():
    train.is_training = False
    train.ready = 0
    if request.method == 'POST':
        add_word_en = request.form.get('add_word')
        delete_word_en = request.form.get('delete_word')
        action = request.form.get('action')
        if action == 'add':
            add_word_en = only_lower_english(add_word_en)
            if add_word_en == "":
                print_add = "Некорректный ввод"
            else:
                # translated_word = translate_text(add_word_en)
                translated_word = translate_en_to_ru_free(add_word_en)
                add_pair_words(add_word_en, translated_word, file_path_dictionary)
                print_add = f'Добавлено: {add_word_en} - {translated_word}'
            current_app.logger.info(print_add)

        elif action == 'delete':
            dictionary = load_dictionary(file_path_dictionary)
            if delete_word_en in dictionary:
                del_pair_words(delete_word_en, file_path_dictionary)
                print_del = f'Удалено: {delete_word_en} - {dictionary[delete_word_en]}'
            else:
                print_del = "Не найдено"
            current_app.logger.info(print_del)

    dictionary = load_dictionary(file_path_dictionary)
    len_dict = len(dictionary)
    return render_template('home_page.html', dictionary=dictionary, len_dict=len_dict)
