import string

sentence = input('Введите предложение: ')
raw_words = sentence.split()
clean_words = []

for word in raw_words:
    clean_word = word.strip(string.punctuation).lower()

    if clean_word and clean_word not in clean_words:
        clean_words.append(clean_word)

print('Список уникальных слов:', clean_words)