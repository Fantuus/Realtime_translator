import json
import tkinter as tk
from translator_online.Config.data import recognition_width, recognition_height, calibration_width_start, calibration_height_start

file_path = 'window_characteristics.json'
def load_dictionary(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return json.load(file)

def save_dictionary(dictionary, file_path):
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(dictionary, file, ensure_ascii=False)


def auto_calibration(app, file_path, forcibly=False):
    wind_charac = load_dictionary(file_path)
    app.logger.info('Проверка условия начала автокалибровки')
    if wind_charac["need_auto_calibration_x_0_y_0"] == "yes" or forcibly:
        app.logger.info('Автокалибровка начата')
        wind_charac["need_auto_calibration_x_0_y_0"] = "no"
        root = tk.Tk()
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        root.destroy()
        wind_charac["translate"]["recognition_width"] = recognition_width
        wind_charac["translate"]["recognition_height"] = recognition_height
        wind_charac["translate"]["window_x_0"] = screen_width*3//4
        wind_charac["translate"]["window_y_0"] = screen_height*2//5
        wind_charac["calibration"]["calibration_width_start"] = calibration_width_start
        wind_charac["calibration"]["calibration_height_start"] = calibration_height_start
        wind_charac["calibration"]["window_x_0"] = screen_width*7//8
        wind_charac["calibration"]["window_y_0"] = screen_height*1//4
        save_dictionary(wind_charac, file_path)
        app.logger.info('Автокалибровка закончена')
    else:
        app.logger.info('Условие автокалибровки не выполнено')

def get_recognition_width_height(file_path):
    wind_charac = load_dictionary(file_path)
    w = wind_charac["translate"]["recognition_width"]
    h = wind_charac["translate"]["recognition_height"]
    return w, h

def get_recognition_x_0_y_0(file_path):
    wind_charac = load_dictionary(file_path)
    x = wind_charac["translate"]["window_x_0"]
    y = wind_charac["translate"]["window_y_0"]
    return x, y

def get_calibration_w_h_x_0_y_0(file_path):
    wind_charac = load_dictionary(file_path)
    w = wind_charac["calibration"]["calibration_width_start"]
    h = wind_charac["calibration"]["calibration_height_start"]
    x_0 = wind_charac["calibration"]["window_x_0"]
    y_0 = wind_charac["calibration"]["window_y_0"]
    return w, h, x_0, y_0

def save_new_calibration(w, h, file_path):
    wind_charac = load_dictionary(file_path)
    wind_charac["translate"]["recognition_width"] = w
    wind_charac["translate"]["recognition_height"] = h
    save_dictionary(wind_charac, file_path)

def save_recognition_x_0_y_0(x_0, y_0, file_path):
    wind_charac = load_dictionary(file_path)
    wind_charac["translate"]["window_x_0"] = x_0
    wind_charac["translate"]["window_y_0"] = y_0
    save_dictionary(wind_charac, file_path)



