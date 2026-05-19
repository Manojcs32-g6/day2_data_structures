numbers = [1, 2, 3, 4, 5, 6, 7]
even = []
odd = []
for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
print("Even Count: ",len(even))
print("Odd Count: ",len(odd))

