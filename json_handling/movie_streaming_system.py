import json
movies = [
    {
        "title": "Interstellar",
        "rating": 8.6,
        "views": 1500000,
        "genre": "Sci-Fi"
    },

    {
        "title": "Bahubali",
        "rating": 8.1,
        "views": 2500000,
        "genre": "Action"
    },

    {
        "title": "Inception",
        "rating": 8.8,
        "views": 3000000,
        "genre": "Sci-Fi"
    },

    {
        "title": "KGF",
        "rating": 8.4,
        "views": 2000000,
        "genre": "Action"
    }
]

with open("movie.json","w") as file:
    json.dump(movies, file, indent=4)
print("JSON file created")

with open ("movie.json","r") as file:
    data = json.load(file)
print(data)
print(type(data))

for i in movies:
    print(i["title"], "->", i["rating"])
above = 0
above_name = ""
for i in movies:
    if i["rating"] > above:
        above = i["rating"]
        above_name = i["title"]
print(above_name,"->",above)
for i in movies:
    if i["rating"] > 8.5:
        print(i["title"],"->",i["rating"])
highest = 0
highest_name = ""
for i in movies:
    if i["views"] > highest:
        highest = i["views"]
        highest_name = i["title"]
print(highest_name,"->",highest)
first = movies[0]
lowest = first["views"]
lowest_name = first["title"]
for i in movies:

    if i["views"] < lowest:
        lowest = i["views"]
        lowest_name = i["title"]

print(lowest_name, "->", lowest)
total = 0
for i in movies:
    total += i["views"]
print(total)
count = 0
total = 0
for i in movies:
    total += i["rating"]
    count += 1
    avg = total / count
print(avg)
movies.append(
    {
        "title": "Pushpa",
        "rating": 8.0,
        "views": 1800000,
        "genre": "Action"
    }
)
print(movies)
mo = ""
for i in movies:
    if i["genre"] == "Sci-Fi":
        mo = i["genre"]
        print(i["title"],"->",mo)
freq = {}
for i in movies:
    genre = i["genre"]
    if genre in freq:
        freq[genre] += 1
    else:
        freq[genre] = 1
print(freq)
highest = 0
highest_genre = ""

for genre, count in freq.items():

    if count > highest:
        highest = count
        highest_genre = genre

print(highest_genre)

