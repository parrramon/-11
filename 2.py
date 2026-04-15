original_list = list(map(int, input('Введите числа через пробел: ').split()))

new_list = original_list.copy()
new_list.remove(3)

print('Новый список:', new_list)