def task3(numbers):
    """3. Максимум вручную (без max() и index())."""
    # берём первый элемент как начальный максимум, так корректно и с отрицательными
    best = numbers[0]
    best_index = 0
    for i in range(len(numbers)):
        # строго больше, поэтому при повторе максимума индекс не перезапишется
        if numbers[i] > best:
            best = numbers[i]
            best_index = i

    print("Задача 3. Максимум вручную")
    print("  Список:", numbers)
    print("  Наибольший элемент:", best)
    print("  Индекс первого вхождения:", best_index)

print("ЗАДАЧА 3")
task3([17, -4, 32, 8, 32, 0, 15])