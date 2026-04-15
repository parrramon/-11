lst1 = list(map(int, input("Введите элементы первого списка через пробел: ").split()))
lst2 = list(map(int, input("Введите элементы второго списка через пробел: ").split()))

start = int(input("Введите начальную позицию: "))
end = int(input("Введите конечную позицию: "))

extracted = lst1[start-1:end]
extracted.reverse()

lst2.extend(extracted)
lst1[start-1:end] = []

print("lst1 =", lst1)
print("lst2 =", lst2)