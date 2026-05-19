import json

student = {
    "name": "Manoj",
    "age": 22,
    "course": "Python"
}

with open("sample.json", "w") as file:

    json.dump(student, file, indent=4)

print("JSON file created")