orders = {
    "ORD001": {
        "customer": "Manoj",
        "items": 3,
        "amount": 2500,
        "status": "Delivered"
    },

    "ORD002": {
        "customer": "Karthik",
        "items": 1,
        "amount": 1200,
        "status": "Pending"
    },

    "ORD003": {
        "customer": "Sneha",
        "items": 5,
        "amount": 5400,
        "status": "Delivered"
    },

    "ORD004": {
        "customer": "Rahul",
        "items": 2,
        "amount": 3000,
        "status": "Cancelled"
    }
}

for ids in orders:
    print(ids)
for info in orders.values():
    print(info["customer"],"->",info["amount"])
highest = 0
highest_name = ""
for info in orders.values():
    if info["amount"] > highest:
        highest = info["amount"]
        highest_name = info["customer"]
print(highest_name,"->",highest)
first = list(orders.values())[0]
lowest = first["amount"]
lowest_name = first["customer"]
for info in orders.values():
    if info["amount"] < lowest:
        lowest = info["amount"]
        lowest_name = info["customer"]
print(lowest_name,"->",lowest)
total = 0
for info in orders.values():
    total += info["amount"]
print(total)
count = 0
total = 0
avg = 0
for info in orders.values():
    total += info["amount"]
    count += 1
    avg = total / count
print(avg)
orders["ORD005"] = {
    "customer": "Anjali",
    "items": 4,
    "amount": 4200,
    "status": "Delivered"
}
print(orders)
for info in orders.values():
    if info["amount"] > 3000:
        print(info["customer"],"->",info["amount"])
for info in orders.values():
    if info["status"] == "Delivered":
        print(info["customer"],"->",info["status"])
total = 0
for info in orders.values():
    total += info["items"]
print(total)

freq = {}
for i in orders.values():
    status = i["status"]
    if status in freq:
        freq[status] += 1
    else:
        freq[status] = 1
print(freq)
highest = 0
highest_name = ""
for info in orders.values():
    if info["items"] > highest:
        highest = info["items"]
        highest_name = info["customer"]
print(highest_name,"->",highest)
