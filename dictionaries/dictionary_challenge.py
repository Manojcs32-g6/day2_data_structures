patients = {
    "P001": {
        "name": "Ravi",
        "age": 45,
        "disease": "Diabetes",
        "bill": 12000
    },

    "P002": {
        "name": "Sneha",
        "age": 30,
        "disease": "Fever",
        "bill": 3000
    },

    "P003": {
        "name": "Karthik",
        "age": 60,
        "disease": "Heart Problem",
        "bill": 50000
    },

    "P004": {
        "name": "Anjali",
        "age": 25,
        "disease": "Fracture",
        "bill": 15000
    }
}

for ids in patients:
    print(ids)

for info in patients.values():
    print(info["name"],"->", info["disease"])
highest = 0
highest_name = ""

for info in patients.values():

    if info["bill"] > highest:
        highest = info["bill"]
        highest_name = info["name"]

print(highest_name, "->", highest)

first = list(patients.values())[0]
lowest = first["bill"]
lowest_name = first["name"]
for info in patients.values():
    if info["bill"] < lowest:
        lowest = info["bill"]
        lowest_name = info["name"]
print(lowest_name, "->", lowest)

total = 0
for info in patients.values():
    total += info["bill"]
print(total)
        
avg = 0
count = 0
for info in patients.values():
    avg += info["age"]
    count += 1
    total = avg / count
print(total)
patients["P005"] = {
    "name" : "manoj",
    "age" : 22,
    "disease": "Cold",
    "bill": 2000
}
print(patients)
for info in patients.values():

    if info["bill"] > 10000:
        print(info["name"], "->", info["bill"])
for info in patients.values():
    if info["age"] > 40:
        print(info["name"], "->", info["age"])

freq = {}
for i in patients.values():
    disease = i["disease"]
    if disease in freq:
        freq[disease] += 1
    else:
        freq[disease] = 1
print(freq)