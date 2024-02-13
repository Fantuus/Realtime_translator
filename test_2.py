import tkinter as tk
from PIL import Image, ImageTk

def update_image():
    # Открываем изображение
    img = Image.open("my_screenshot.png")

    # Обновляем координаты и размеры области
    # x, y, width, height = 5, 5, 110, 30  # Новые значения
    global width
    width += 1
    # Обрезаем изображение по новым координатам и размерам
    cropped_img = img.crop((x, y, x + width, y + height))

    # Конвертируем обрезанное изображение в формат, поддерживаемый Tkinter
    tk_img = ImageTk.PhotoImage(cropped_img)

    # Обновляем изображение на метке
    label.configure(image=tk_img)
    label.image = tk_img  # Необходимо сохранить ссылку на объект изображения

    # Вызываем эту же функцию через 2000 миллисекунд (2 секунды)
    root.after(50, update_image)

# Создаем корневое окно
root = tk.Tk()

# Указываем координаты и размеры начальной области
x, y, width, height = 10, 10, 100, 20

# Открываем изображение
img = Image.open("my_screenshot.png")

# Обрезаем изображение по начальным координатам и размерам
cropped_img = img.crop((x, y, x + width, y + height))

# Конвертируем обрезанное изображение в формат, поддерживаемый Tkinter
tk_img = ImageTk.PhotoImage(cropped_img)

# Создаем метку и устанавливаем изображение
label = tk.Label(root, image=tk_img)
label.pack()

# Вызываем функцию для обновления изображения с заданным интервалом
root.after(2000, update_image)

# Запускаем главный цикл Tkinter
root.mainloop()
