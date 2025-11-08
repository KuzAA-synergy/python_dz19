# 03 Буквы любят цифры

input = ("a, 2, b, 4, c, 5, d, 8, e, 9", "a, 2, b, 3, c, 5, d, 7, e, 11")

for input_string in input:
    elements = input_string.split(',')
    elements = [item.strip() for item in elements]

    nums = [int(x) for x in elements if x.isdigit()]
    even_nums = [x for x in nums if x % 2 == 0]

    if len(even_nums) >= 2:
        squared_evens = [x**2 for x in even_nums]
        products = [even_nums[i]*even_nums[i+1] for i in range(len(even_nums)-1)]
        final_result = squared_evens + products
    else:
        final_result = '-'.join(elements)

    print(final_result)