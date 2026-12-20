def task5_new_list(numbers):
    """5a. Циклический сдвиг вправо с созданием нового списка."""
    shifted = []
    # последний элемент по индексу -1 становится первым
    shifted.append(numbers[-1])
    # остальные идут со сдвигом на одну позицию вправо, последний уже добавлен
    for i in range(len(numbers) - 1):
        shifted.append(numbers[i])

    print("Задача 5a. Сдвиг с новым списком")
    print("  Было:", numbers)
    print("  Стало:", shifted)

print("ЗАДАЧА 5")
task5_new_list([1, 2, 3, 4])