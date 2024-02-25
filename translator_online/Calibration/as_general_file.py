from pynput import keyboard

def on_press(key):
    if key == keyboard.Key.f4:
        from translator_online.Calibration import Manual_calibration


with keyboard.Listener(on_press=on_press) as listener:
    listener.join()