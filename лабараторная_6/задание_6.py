# -*- coding: utf-8 -*-
"""6. Успешные результаты."""

results = {"Аня": 85, "Борис": 54, "Вера": 91}

# items() отдаёт ключ и значение парами, поэтому их удобно распаковать в name и score
for name, score in results.items():
    if score >= 60:
        print(f"{name} — {score}")
