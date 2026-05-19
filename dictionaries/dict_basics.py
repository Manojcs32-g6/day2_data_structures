student = {
    "name": "Manoj",
    "age": 22,
    "course": "Python"
}
print(student["name"])
print(student["course"])
student["age"] = 23
print(student)
student["city"] = "Vijayawada"
print(student)
student.pop("course")
print(student)