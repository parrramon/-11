lst = list(map(int, input("Введите элементы списка через пробел: ").split()))
command = input("Введите команду: ")

direction = command[0]
shift = int(command[1:])

shift = shift % len(lst)

if direction == 'R':
    lst = lst[-shift:] + lst[:-shift]
else:
    lst = lst[shift:] + lst[:shift]

print("Результат:", lst)