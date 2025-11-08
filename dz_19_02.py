# 02 Списковый синхрон
"""
Условие задачи не корректное, судя по выводу данных.
Если длина хотя бы одного
из списков БОЛЬШЕ min_count, то программа должна вернуть срез (slice)
из первых min_count элементов из каждого списка, а затем создать
новый список из их попарных произведений.
"""

list1 = [1, 2, 3, 4, 5]
list2 = [10, 9, 8, 7, 6]
min_count = 4

new_list = []

if len(list1) < min_count and len(list2) < min_count:
    for i in range(len(list1)):
        product = list1[i] * list2[i]
        new_list.append(product)
else:
    sliced_list1 = list1[:min_count]
    sliced_list2 = list2[:min_count]
    
    for i in range(len(sliced_list1)):
        product = sliced_list1[i] * sliced_list2[i]
        new_list.append(product)

print(new_list)