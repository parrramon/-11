def sort_string(s):
    char_list = list(s)
    char_list.sort()
    sorted_string = ''.join(char_list)
    
    return sorted_string


text = input('Введите строку: ')
result = sort_string(text)
print(result)