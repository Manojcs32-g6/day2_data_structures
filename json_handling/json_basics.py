import json

company = {
    "company": "Google",
    "role": "Data Scientist",
    "salary": 120000
}

json_data = json.dumps(company)
print(json_data)
print(type(json_data))

stri = '{"city": "Vijayawada", "state": "AP"}'
new_data = json.loads(stri)
print(new_data)
print(type(new_data))