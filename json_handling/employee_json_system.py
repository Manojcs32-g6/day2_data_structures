import json
employees = [
    {
        "name": "Manoj",
        "salary": 35000,
        "department": "Python"
    },

    {
        "name": "Karthik",
        "salary": 50000,
        "department": "AI"
    },

    {
        "name": "Sneha",
        "salary": 45000,
        "department": "ML"
    }
]

with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)
print("JSON file created") 

with open("employees.json","r") as file:
    data = json.load(file)
print(data)
print(type(data))

for i in data:
    print(i["name"],"->",i["salary"])

for i in data:
    if i["salary"] > 40000:
        print(i["name"],"->",i["salary"])
highest = 0
highest_names = ""
for i in data:
    if i["salary"] > highest:
        highest = i["salary"]
        highest_names = i["name"]
print(highest_names,"->",highest)
