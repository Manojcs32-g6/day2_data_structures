student = {
    "name": "Manoj",
    "age": 22,
    "course": "Python"
}

for key, value in student.items():
    print(key, value)
    print("name" in student)
students = {
    "student1": {
        "name": "Manoj",
        "age": 22
    },
    "student2": {
        "name": "Karthik",
        "age": 21
    }
}

print(students["student1"]["name"]) 

