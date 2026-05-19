squares = [i * i for i in range(1,11)]
print(squares)

even = [i for i in range(21) if i % 2 == 0]
print(even)

name = "riyazzzzzzzz"
unique = []
[unique.append(i) for i in name if i not in unique]
print(unique)

n = ["python", "ai", "ml"]
upper = [i.upper() for i in n]
print(upper)

s = ["apple", "banana", "cat"]
length = [len(i) for i in s]
print(length)