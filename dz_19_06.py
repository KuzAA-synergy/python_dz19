# 06 Фруктам нужен порядок

fruits = ["orange", "grape", "strawberry", "banana", "kiwi"]
print(fruits, "\nОжидаемые выходные данные:")

for i in range(len(fruits)):
    swapped = False
    for j in range(len(fruits) - i - 1):
        if len(fruits[j]) > len(fruits[j + 1]):
            fruits[j], fruits[j + 1] = fruits[j + 1], fruits[j]
            swapped = True
    if swapped: print(fruits)

print(f"Отсортированный результат:\n{fruits}")