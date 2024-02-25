from translator_online.Dictionary.Edit_dictionary import values_from_dictionary
import threading
from translator_online.Routes.Display_translation import bool_cursor_inside_window
def change_word_by_scroll(app, file_path_dictionary, wind, dy):
    if wind.label != None:
        if bool_cursor_inside_window(wind):
            app.logger.info('Начинается обработка смены слова')
            if wind.ind + dy > wind.ind_max:
                app.logger.info('Это уже и так последнее слово. Дальше нету')
                wind.ind = wind.ind_max
            elif wind.ind + dy < 0:
                app.logger.info('Это уже и так первое слово. Раньше нету')
                wind.ind = 0
            else:
                wind.ind += dy
                app.logger.info(f'Индекс переведённого слова - {wind.ind}')
            value = values_from_dictionary(file_path_dictionary)[wind.ind]
            thread_window = threading.Thread(target=wind.show_text_in_window, args=(value,))
            thread_window.start()

