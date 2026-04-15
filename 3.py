import string

sentence = input('Введите предложение: ')
raw_words = sentence.split()
clean_words = []

for word in raw_words:
    clean_word = word.strip(string.punctuation)

    if clean_word:
        clean_words.append(clean_word)

print('Список слов:', clean_words)