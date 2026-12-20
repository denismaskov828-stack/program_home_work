def task4(numbers):
    #4. Только чётные (через append)
    evens = []
    for number in numbers:
        # остаток 0 значит число чётное, для 0 и отрицательных это тоже работает
        if number % 2 == 0:
            evens.append(number)

    print("Задача 4. Только чётные")
    print("  Исходный список:", numbers)
    print("  Чётные числа:", evens)
    print("  Найдено чисел:", len(evens))

print("ЗАДАЧА 4")
task4([3, 8, 15, 22, 7, 10, 0, 41])