numbers = list(map(int, input('Введите числа через пробел: ').split()))
even_numbers_summ = 0
odd_numbers_summ = 0

for num in numbers:
    if num % 2 == 0:
        even_numbers_summ += num
    else:
        odd_numbers_summ += num

print('Сумма чётных: ', even_numbers_summ)
print('Сумма нечётных: ', odd_numbers_summ)
