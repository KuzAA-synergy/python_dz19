# 04 Генератор

table_data = "1, 2, 3, 4, 5\n10, 9, 8, 7, 6\n3, 6, 9, 12, 15"
rows = table_data.split('\n')
lists_of_numbers = [[int(n) for n in row.split(',')] for row in rows]

lists_of_odds = [
    [x for x in row if x % 2 == 0] for row in lists_of_numbers if any(x % 2 == 0 for x in row)
]

output_lists = [
    [x**2 for x in row if x % 2 == 0] + [sum(row)] for row in lists_of_odds
]

print(output_lists)