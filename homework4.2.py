# Task 4.2

lst = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

result = sum(lst[::2])* lst[-1] if lst else 0
print(result)