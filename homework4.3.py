# Task 4.3

import random

length = random.randint(3, 10)
lst = [random.randint(0, 10) for _ in range(length)]

print(lst)

new_lst = [lst[0], lst[2], lst[-2]]

print(new_lst)