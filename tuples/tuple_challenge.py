numbers = (10, 20, 30, 40, 50, 20, 10, 60, 70, 30)


print(numbers)
print(numbers[0])
print(numbers[-1])


print(len(numbers))


print(50 in numbers)


print(numbers.count(10))


largest = numbers[0]
smallest = numbers[0]

for i in numbers:

    if i > largest:
        largest = i

    if i < smallest:
        smallest = i

print("Largest:", largest)
print("Smallest:", smallest)


print(numbers[::-1])


numbers_list = list(numbers)
print(numbers_list)


unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)

print("Without Duplicates:", unique)

# OR using set
print(list(set(numbers)))


even = []
odd = []

for i in numbers:

    if i % 2 == 0:
        even.append(i)

    else:
        odd.append(i)

print("Even Numbers:", even)
print("Odd Numbers:", odd)

print("Even Count:", len(even))
print("Odd Count:", len(odd))


largest = numbers[0]
second_largest = numbers[0]

for i in numbers:

    if i > largest:
        second_largest = largest
        largest = i

    elif i > second_largest and i != largest:
        second_largest = i

print("Second Largest:", second_largest)