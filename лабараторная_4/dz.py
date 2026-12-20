def task1(items):
    #1. Список покупок.
    shopping = []                 
    # копируем по одному элементу, чтобы не менять исходный список
    for item in items:
        shopping.append(item)
    shopping.append("сыр")        # добавление в конец
    shopping.insert(0, "вода")    # insert сдвигает остальные элементы вправо
    shopping.remove("молоко")     # remove ищет по значению и удаляет первое совпадение

    print("Задача 1. Список покупок")
    print("  Итоговый список:", shopping)
    print("  Длина списка:", len(shopping))


task1(["хлеб", "молоко", "яйца"])