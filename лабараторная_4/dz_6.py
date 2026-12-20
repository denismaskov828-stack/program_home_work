
def task6(numbers):
    """6. Проверка сортировки по возрастанию с break."""
    is_sorted = True
    # сравниваем только соседей, поэтому цикл идёт до len - 1
    for i in range(len(numbers) - 1):
        if numbers[i] > numbers[i + 1]:
            # нашли пару, где следующий меньше предыдущего, дальше проверять смысла нет
            is_sorted = False
            print("  Не отсортирован")
            break
        # иначе продолжаем проверку
    if is_sorted:
        print("  Отсортирован")
    print("  Список:", numbers)

print("ЗАДАЧА 6")
task6([1, 3, 3, 7, 9])

task6([2, 5, 4, 8])

task6([6])