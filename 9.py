import string

text = []
while True:
    line = input()
    if line == '':
        break
    text.append(line)

full_text = ' '.join(text)
words = full_text.split()

cleaned_words = []
for word in words:
    clean_word = word.strip(string.punctuation).lower()
    if clean_word:
        cleaned_words.append(clean_word)

word_count = {}
word_order = []

for word in cleaned_words:
    if word not in word_count:
        word_count[word] = 0
        word_order.append(word)
    word_count[word] += 1

sorted_words = sorted(word_order, key=lambda w: word_count[w], reverse=True)

for word in sorted_words:
    print(word)