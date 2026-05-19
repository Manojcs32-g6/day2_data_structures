numbers = [1, 2, 2, 3, 4, 4, 5]
print(set(numbers))

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

list1 = set(list1)
list2 = set(list2)
print(list1.intersection(list2))
print(list1.symmetric_difference(list2))