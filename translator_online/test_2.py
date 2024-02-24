from pympler import asizeof

a= 56666666666666666666666666666666666666666

# Измеряем объем памяти переменной
memory_size = asizeof.asizeof(a)
print(f"Memory size of your_variable: {memory_size} bytes")
