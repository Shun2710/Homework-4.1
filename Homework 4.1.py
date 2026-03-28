# Task 4.1

lst = [0,5,0,7,0,9,3]

non_zeros = [x for x in lst if x != 0]
zeros = [x for x in lst if x == 0]

result = non_zeros + zeros
print(result)