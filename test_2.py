from flask import Flask
from pynput import keyboard
import threading
import Test_3  # Импортируем модуль с другими функциями

app = Flask(__name__)

@app.route('/')
def index():
    return 'Привет, мир!'

def on_press(key):
    try:
        if key == keyboard.Key.f2:
            app.logger.info('Клавиша "a" была нажата!')
            Test_3.some_function(app)
    except AttributeError:
        pass

def run_flask():
    app.run(debug=True)

if __name__ == '__main__':
    app_thread = threading.Thread(target=run_flask)
    app_thread.start()

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()
