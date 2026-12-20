# -*- coding: utf-8 -*-
"""
Списки и цикл for: базовые задания.
Встроенные sum(), max(), min(), sort(), sorted(), reverse() не используются.
Каждая задача оформлена отдельным блоком и проверена на двух списках,
включая список из одного элемента.
"""


def task1(items):
    """1. Список покупок."""
    shopping = []                 # создаём копию, чтобы не менять исходный список
    for item in items:
        shopping.append(item)
    shopping.append("сыр")        # в конец
    shopping.insert(0, "вода")    # в начало
    shopping.remove("молоко")     # удаляем по значению

    print("Задача 1. Список покупок")
    print("  Итоговый список:", shopping)
    print("  Длина списка:", len(shopping))


def task2(marks):
    """2. Средний балл (без sum())."""
    total = 0
    for mark in marks:
        total += mark
    average = total / len(marks)

    print("Задача 2. Средний балл")
    print("  Оценки:", marks)
    print("  Сумма:", total)
    print(f"Средний балл: {average:.2f}")


def task3(numbers):
    """3. Максимум вручную (без max() и index())."""
    best = numbers[0]
    best_index = 0
    for i in range(len(numbers)):
        if numbers[i] > best:     # строго больше, поэтому сохраняется ПЕРВОЕ вхождение
            best = numbers[i]
            best_index = i

    print("Задача 3. Максимум вручную")
    print("  Список:", numbers)
    print("  Наибольший элемент:", best)
    print("  Индекс первого вхождения:", best_index)


def task4(numbers):
    """4. Только чётные (через append)."""
    evens = []
    for number in numbers:
        if number % 2 == 0:
            evens.append(number)

    print("Задача 4. Только чётные")
    print("  Исходный список:", numbers)
    print("  Чётные числа:", evens)
    print("  Найдено чисел:", len(evens))


def task5_new_list(numbers):
    """5a. Циклический сдвиг вправо с созданием нового списка."""
    shifted = []
    shifted.append(numbers[-1])           # последний элемент становится первым
    for i in range(len(numbers) - 1):
        shifted.append(numbers[i])

    print("Задача 5a. Сдвиг с новым списком")
    print("  Было:", numbers)
    print("  Стало:", shifted)


def task5_in_place(numbers):
    """5b. Циклический сдвиг вправо на месте, без нового списка."""
    # последний элемент при сдвиге затрётся, поэтому сохраняем его заранее
    last = numbers[-1]
    # идём с конца, чтобы не потерять элементы, которые ещё не сдвинули
    for i in range(len(numbers) - 1, 0, -1):
        numbers[i] = numbers[i - 1]
    numbers[0] = last

    print("Задача 5b. Сдвиг на месте")
    print("  Стало:", numbers)


def task6(numbers):
    """6. Проверка сортировки по возрастанию с break."""
    is_sorted = True
    # хватает сравнить соседние элементы: если все пары по возрастанию, список отсортирован
    for i in range(len(numbers) - 1):
        if numbers[i] > numbers[i + 1]:
            is_sorted = False
            print("  Не отсортирован")
            break  # нашли нарушение, дальше проверять незачем
        # иначе продолжаем проверку
    print("  Отсортирован")
    print("  Список:", numbers)


def show_line():
    print("-" * 60)


# Запуск задач на тестовых данных

show_line()
print("ЗАДАЧА 1")
task1(["хлеб", "молоко", "яйца"])
show_line()
# второй набор обязан содержать молоко, иначе remove упадёт с ошибкой
task1(["молоко"])

show_line()
print("ЗАДАЧА 2")
task2([5, 4, 3, 5, 5, 4, 2])
show_line()
task2([4])

show_line()
print("ЗАДАЧА 3")
task3([17, -4, 32, 8, 32, 0, 15])
show_line()
task3([-7])

show_line()
print("ЗАДАЧА 4")
task4([3, 8, 15, 22, 7, 10, 0, 41])
show_line()
task4([5])

show_line()
print("ЗАДАЧА 5")
task5_new_list([1, 2, 3, 4])
task5_in_place([1, 2, 3, 4])
show_line()
# на списке из одного элемента сдвиг ничего не меняет, это тоже проверяем
task5_new_list([9])
task5_in_place([9])

show_line()
print("ЗАДАЧА 6")
task6([1, 3, 3, 7, 9])
show_line()
task6([2, 5, 4, 8])
show_line()
task6([6])
show_line()
