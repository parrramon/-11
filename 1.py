print('Введите 10 целых чисел через пробел:')

original_list = list(map(int, input().split()))
new_list = [original_list[i-1] + original_list[i+1] for i in range(1, 9)]

print('Новый список:', new_list)