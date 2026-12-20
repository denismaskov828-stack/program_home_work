# -*- coding: utf-8 -*-
"""1. Очистка и регистр."""

text = "  Привет, Python!  "
# strip() возвращает новую строку, исходная text не меняется
cleaned = text.strip()          # убираем пробелы по краям

print(cleaned)                  # обычная строка
print(cleaned.upper())          # верхний регистр
print(cleaned.lower())          # нижний регистр
