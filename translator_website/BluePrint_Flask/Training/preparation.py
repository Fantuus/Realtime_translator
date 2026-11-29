from flask import Blueprint, render_template, current_app
from translator_website.data import file_path_dictionary    #from main
from translator_website.for_training import train                   #from main
from translator_online.Dictionary.Edit_dictionary import load_dictionary


preparation_for_training_blueprint = Blueprint("preparation_for_training", __name__)

@preparation_for_training_blueprint.route('/preparation_for_training')
def preparation_for_training():
    dictionary = load_dictionary(file_path_dictionary)
    len_dict = len(dictionary)
    if len_dict == 0:
        current_app.logger.info("Тренировка не начата. Словарь пуст")
        return render_template('zero_pair_for_start_train.html')
    else:
        current_app.logger.info("Подготовка к тренировке. Перемешивание слов")
        train.form_queue(len_dict)
    return render_template('from_preparation_to_training.html')