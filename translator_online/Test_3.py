from pynput import keyboard, mouse
from flask import Flask
import threading
from test_2 import Window
app = Flask(__name__)
@app.route('/')
def index():
    return 'Привет, мир!'
def on_press(key):
    if key == keyboard.Key.f2:
        # Создаем два потока
        thread1 = threading.Thread(target=wind.show_text_in_window)
        # Запускаем поток
        thread1.start()
    print(wind.label)


def on_scroll(x, y, dx, dy):
    if dy < 0: #down
        thread3 = threading.Thread(target=wind.update_text_in_window('Новый текст f3'))
        thread3.start()
    else: #up
        wind.update_text_in_window('Новый текст f4')
    print(wind.label)

def run_flask():
    app.run(debug=True)

def run_listner_keyboard():
    # Обработка клавиатурных событий в основном потоке
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()
def run_listner_mouse():
    with mouse.Listener(on_scroll=on_scroll) as listener:
        listener.join()

if __name__ == '__main__':
    wind = Window()
    # Flask запускается в отдельном потоке
    app_thread = threading.Thread(target=run_flask)
    app_thread.start()

    app_thread_2 = threading.Thread(target=run_listner_keyboard)
    app_thread_2.start()

    app_thread_3 = threading.Thread(target=run_listner_mouse)
    app_thread_3.start()

