def count_holes_in_word(word, hole_letters):
    count = 0
    for letter in word:
        if letter in hole_letters:
            count += 1
    return count


def count_all_letters(text, hole_letters):
    with_holes = 0
    without_holes = 0

    for char in text:
        if char.isalpha():
            if char in hole_letters:
                with_holes += 1
            else:
                without_holes += 1

    return with_holes, without_holes


def find_words_with_holes(words, hole_letters, min_holes=2):
    result = []
    for word in words:
        if count_holes_in_word(word, hole_letters) >= min_holes:
            result.append(word)
    return result


hole_letters = 'abdegopq'
text = input("Введите строку (слова через пробел в нижнем регистре): ")
holes_count, no_holes_count = count_all_letters(text, hole_letters)

words = text.split()
words_with_holes = find_words_with_holes(words, hole_letters, 2)

print("Букв с отверстиями: ", holes_count)
print("Букв без отверстий: ", no_holes_count)
print("Слова с 2+ буквами с отверстиями: ", words_with_holes)