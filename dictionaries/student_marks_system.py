students = {
    "Manoj": 85,
    "Karthik": 90,
    "Rahul": 78
}

for names in students:
    print(names)
highest = 0
for marks in students.values():
    if marks > highest:
        highest = marks
print("Highest marks ",highest)

total = 0
count = 0
for marks in students.values():
    total += marks
    count += 1
average = total / count
print("Average marks: ",average)