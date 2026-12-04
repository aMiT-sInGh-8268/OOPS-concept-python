import json
food_ratings = {"Organic Dog Food":2,"Human Food":10}
json.dumps(food_ratings)
print(food_ratings)

person = {
    "name": "Priya",
    "isTall": True,
    "hobbies": ["eating", "sleeping", "traveling"],
    "age": 25,
    "address": {
        "work": None,
        "home":["India","Delhi"]
},
"friends":[
    {
        "name":"Neha",
        "hobbies":["eating","sleeping","reading"]
    },
    {
        "name":"Sneha",
        "hobbies":["running","swimming"]
    }
]
}

with open("hello_person.json", mode="w" ,encoding="utf-8") as write_file:
    json.dump(person, write_file)