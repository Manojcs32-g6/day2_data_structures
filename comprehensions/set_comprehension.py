squares = {i * i for i in range(1,11)}
print(squares)

even = {i for i in range(1,21) if i % 2 == 0}
print(even)

name = "programming"
unique = {i for i in name if i in "aeiou"}
print(unique)

n = ["apple", "banana", "cat", "dog"]
length = {len(i) for i in n}
print(length)