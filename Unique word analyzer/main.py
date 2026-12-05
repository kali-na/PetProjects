def get_words(text):
    """Возвращает список очищенных слов в нижнем регистре."""
    words = []
    for raw in text.lower().split():
        word = raw.strip(".,!?;:-—\"'()«»")
        if word:
            words.append(word)
    return words


def text_stats(words):
    """Возвращает кортеж: (всего слов, уникальных слов)."""
    return len(words), len(set(words))


print("=== Анализатор уникальных слов ===")

text1 = input("Введите первый текст: ")
words1 = get_words(text1)

total, unique = text_stats(words1)
unique_words = sorted(set(words1))

print()
print(f"Всего слов: {total}")
print(f"Уникальных слов: {unique}")
print(f"Повторов: {total - unique}")
print("Уникальные слова:", ", ".join(unique_words))

print()
answer = input("Сравнить со вторым текстом? (да/нет): ").strip().lower()

if answer == "да":
    text2 = input("Введите второй текст: ")
    set1 = set(words1)
    set2 = set(get_words(text2))

    print()
    print("Общие слова:", ", ".join(sorted(set1 & set2)) or "нет")
    print("Только в первом:", ", ".join(sorted(set1 - set2)) or "нет")
    print("Только во втором:", ", ".join(sorted(set2 - set1)) or "нет")
