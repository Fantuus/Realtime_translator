import tkinter as tk
import pyautogui
from translator_online.Config.Edit_window_characteristics import get_recognition_x_0_y_0, save_recognition_x_0_y_0
from pympler import asizeof

class Window():
    def __init__(self, file_path_chararter):
        self.file_path_chararter = file_path_chararter
        self.label = None
        self.root = None
        self.text = None
        self.ind = None
        self.ind_max = None
    def show_text_in_window(self, text):
        if self.label == None:
            root = tk.Tk()
            # root.overrideredirect(True)
            font = ("Helvetica", 20)
            label = tk.Label(root, text=text, font=font)
            label.pack()
            self.label = label
            self.text = text
            root.attributes("-topmost", True)
            root.attributes('-toolwindow', True)
            root.title("")
            x, y = get_recognition_x_0_y_0(self.file_path_chararter)
            root.geometry(f"+{x}+{y}")
            self.root = root
            root.protocol("WM_DELETE_WINDOW", lambda: destroy_window(self))

            root.mainloop()
            #Добавить последние координаты x_0  y_0
            self.label = None
            self.root = None
            self.text = None
        else:
            self.update_text_in_window(text)


    def update_text_in_window(self, text):
        self.label.config(text=text)
        self.text = text

    def get_window_coordinates(self):
        self.root.update()
        x_0 = self.root.winfo_x()
        y_0 = self.root.winfo_y()
        # width = self.root.winfo_width()
        # height = self.root.winfo_height()
        total_width = self.root.winfo_width() + 2 * (self.root.winfo_rootx() - self.root.winfo_x())
        total_height = self.root.winfo_height() + self.root.winfo_rooty() - self.root.winfo_y()
        return x_0, y_0, total_width, total_height


def bool_cursor_inside_window(wind):
    x_mouse, y_mouse = pyautogui.position()
    x_0, y_0, width, height = wind.get_window_coordinates()
    if (x_0 <= x_mouse <= x_0 + width) and (y_0 <= y_mouse <= y_0 + height):
        return True
    else:
        return False


def destroy_window(wind):
    if wind.label != None:
        if bool_cursor_inside_window(wind):
            x_0, y_0, total_width, total_height = wind.get_window_coordinates()
            save_recognition_x_0_y_0(x_0,y_0, wind.file_path_chararter)
            wind.label = None
            wind.text = None
            wind.root.destroy()  #закрытие нажатием колёсиком дальше не идёт и потом калибровка f4 не работает
            wind.root = None
