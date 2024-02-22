import tkinter as tk
import time

def get_window_coordinates(window):
    window.update()
    x_0 = window.winfo_x()
    y_0 = window.winfo_y()
    width = window.winfo_reqwidth()
    height = window.winfo_reqheight()
    return x_0, y_0, width, height


# Пример использования
root = tk.Tk()
root.geometry("50x50+1100+5")
x,y,width,height = get_window_coordinates(root)
root.update()
print(f"Координаты верхнего левого угла окна: {x,y,width,height}")
# time.sleep(1)
# a = 200
# root.geometry(f"{a}x{a}+100+50")

root.mainloop()






