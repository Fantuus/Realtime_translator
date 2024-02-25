import tkinter as tk
from PIL import Image, ImageTk
from pynput import keyboard
import pyautogui
from translator_online.Config.Edit_window_characteristics import get_calibration_w_h_x_0_y_0, save_new_calibration


class Calibrat():
    def __init__(self,file_path_chararter, file_path_screen):
        self.root = None
        self.label = None
        self.file_path_chararter = file_path_chararter
        self.file_path_screen = file_path_screen

    def calibration(self, app):
        app.logger.info('Начата ручная калибровка')
        listener = keyboard.Listener(on_press=lambda key: on_press(key, selff=self))
        listener.start()

        x_mouse, y_mouse = pyautogui.position()
        im2 = pyautogui.screenshot(self.file_path_screen)

        self.width, self.height, win_x_0, win_y_0 = get_calibration_w_h_x_0_y_0(self.file_path_chararter)

        # Создаем корневое окно
        root = tk.Tk()
        self.x_0 = x_mouse - self.width // 2
        self.y_0 = y_mouse - self.height // 2

        img = Image.open(self.file_path_screen)
        cropped_img = img.crop((self.x_0, self.y_0, self.x_0 + self.width, self.y_0 + self.height))
        tk_img = ImageTk.PhotoImage(cropped_img)

        label = tk.Label(root, image=tk_img)
        root.attributes("-topmost", True)
        root.attributes('-toolwindow', True)
        root.title("Калибровка")
        root.geometry(f"+{win_x_0}+{win_y_0}")
        self.root = root
        self.label = label
        label.pack()
        root.attributes("-topmost", True)
        root.mainloop()
        save_new_calibration(self.width, self.height, self.file_path_chararter)
        app.logger.info('Ручная калибровка закончена')
        self.label = None
        self.label = None
        self.root = None

    def update_image(self, dx, dy, dwidth, dheight):
        img = Image.open(self.file_path_screen)
        self.x_0 += dx
        self.width += dwidth
        self.y_0 += dy
        self.height += dheight
        cropped_img = img.crop((self.x_0, self.y_0, self.x_0 + self.width, self.y_0 + self.height))
        tk_img = ImageTk.PhotoImage(cropped_img)
        self.label.configure(image=tk_img)
        self.label.image = tk_img


def on_press(key, selff):
    if key == keyboard.Key.right:
        # print('r')
        selff.update_image(0, 0, 1, 0)
    if key == keyboard.Key.down:
        # print('d')
        selff.update_image(0, 0, 0, 1)
    if key == keyboard.Key.left:
        # print('l')
        selff.update_image(-1, 0, 0, 0)
    if key == keyboard.Key.up:
        # print('u')
        selff.update_image(0, -1, 0, 0)

