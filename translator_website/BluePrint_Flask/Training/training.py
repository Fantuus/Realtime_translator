from flask import Blueprint, render_template, request, current_app
from translator_website.for_training import train                   #from main


training_blueprint = Blueprint("training", __name__)

@training_blueprint.route('/training', methods=['POST', 'GET'])
def training():
    if request.method == 'GET':
        if train.ready == train.count_pairs:
            current_app.logger.info("Тренировка пройдена успешно")
            return render_template('training_completed.html', num=train.ready)
        if train.is_training == False:
            train.first_show()
            current_app.logger.info("Тренировка началась")
        return render_template('training.html', show_now=train.show_now, ready=train.ready)

    elif request.method == 'POST':
        data = request.get_json()
        if data['del_ind'][0] == data['del_ind'][1]:
            current_app.logger.info("Найдена пара")
            del_ind = int(data['del_ind'][0])
            train.display_new_pair(del_ind)
        return render_template('training.html', show_now=train.show_now, ready=train.ready)