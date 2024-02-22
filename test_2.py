import tkinter as tk

def get_window_size(window):
    width = window.winfo_width()
    height = window.winfo_height()
    frame_width = window.winfo_rootx() - window.winfo_x()
    frame_height = window.winfo_rooty() - window.winfo_y()
    total_width = width + 2 * frame_width
    total_height = height + frame_height
    return total_width, total_height

# Создаем окно
root = tk.Tk()
root.title("Пример окна")
root.update()
# Узнаем полный размер окна
window_size = get_window_size(root)
print("Полный размер окна:", window_size)

# Запускаем главный цикл обработки событий
root.mainloop()
