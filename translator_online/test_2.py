import re


def process_string(input_string):
    # Используем регулярное выражение для удаления всего, кроме маленьких английских букв и пробелов
    processed_string = re.sub(r'[^a-z ]', '', input_string.lower())

    # Удаляем пробелы в начале и в конце строки
    processed_string = processed_string.strip()

    return processed_string


# Пример использования
input_string = "Пример 123 строки! Только ENGLISH 456 буквы."
result = process_string(input_string)
print(result)
