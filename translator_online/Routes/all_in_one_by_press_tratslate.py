import pyautogui
import threading
from translator_online.Routes.Text_recognition import OCR
from translator_online.Routes.Text_processing_and_translation import from_recognized_text_to_json, translate_text, only_lower_english
from translator_online.Dictionary.Edit_dictionary import add_pair_words, already_translated_before, values_from_dictionary, old_world_to_the_end_of_dictionary
from translator_online.Config.Edit_window_characteristics import auto_calibration, get_recognition_width_height, get_recognition_x_0_y_0

def translate(app, file_path_chararter, file_path_screen, file_path_dictionary, wind):
    auto_calibration(app, file_path_chararter) #Если это самый первый запуск
    x, y = pyautogui.position()
    recognition_width, recognition_height = get_recognition_width_height(file_path_chararter)
    # im2 = pyautogui.screenshot(file_path, region=(x - 80, y - 25, 160, 25))
    im2 = pyautogui.screenshot(file_path_screen, region=(
    x - recognition_width // 2, y - recognition_height, recognition_width, recognition_height))

    app.logger.info('Начинается распознование текста')
    file_json_output_path = OCR(file_path_screen)
    # print('\nfile_json_output_path:  ', file_json_output_path)

    app.logger.info('Начинается обработка всего распознанного теста')
    text_value = from_recognized_text_to_json(file_json_output_path, x - (x - recognition_width // 2))
    # print('\ntext_value:  ', text_value)

    app.logger.info('Начинается очистка текста')
    text_value = only_lower_english(text_value)

    translated_text = already_translated_before(text_value, file_path_dictionary)
    need_translate = True
    if translated_text == None:
        app.logger.info('Начинается перевод')
        translated_text = translate_text(text_value)
        # print('\ntranslated_text:  ', translated_text)
    else:
        need_translate = False
        app.logger.info('Слово найдено в базе словаря')
        # print('\ntranslated_text:  ', translated_text)

    app.logger.info('Начинается вывод перевода на экран')
    # wind.show_text_in_window(translated_text)
    thread_window = threading.Thread(target=wind.show_text_in_window, args=(translated_text,))
    thread_window.start()


    if (text_value != "Ошибка распознования  ") and (translated_text != "Ошибка распознования  "):
        app.logger.info('Начинается добавление в словарь')
        add_pair_words(text_value, translated_text, file_path_dictionary)

    if need_translate == False: #для корректной работы колёсиком мыши
        app.logger.info('Начинается перенос пары в конец славаря')
        old_world_to_the_end_of_dictionary(text_value, translated_text, file_path_dictionary)

    wind.ind = len(values_from_dictionary(file_path_dictionary)) - 1
    wind.ind_max = wind.ind
    app.logger.info(f'Индекс переведённого слова - {wind.ind}. Это последнее слово, переведено только что.')

    # show_text_in_window(translated_text_full)
