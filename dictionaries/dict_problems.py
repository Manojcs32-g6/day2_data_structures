text = "python is easy and python is powerful"
a = text.split()
freq = {}
for i in a:
    if i in freq:
        freq[i] = freq[i] + 1
    else:
        freq[i] = 1
print(freq)