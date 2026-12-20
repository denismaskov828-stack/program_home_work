# -*- coding: utf-8 -*-
"""7. Частота слов."""

text = "москва казань москва"
words = text.split()

freq = {}
for word in words:
    # если слова ещё нет, get() вернёт 0, иначе текущий счётчик
    freq[word] = freq.get(word, 0) + 1

# словарь запоминает порядок добавления ключей, поэтому вывод идёт по первому появлению слова
for word, count in freq.items():
    print(word, count)
