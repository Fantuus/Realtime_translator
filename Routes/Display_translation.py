import tkinter as tk
import pyautogui

class Window():
    def __init__(self):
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
            self.root = root
            root.mainloop()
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
            wind.label = None
            wind.text = None
            wind.root.destroy()
            wind.root = None
