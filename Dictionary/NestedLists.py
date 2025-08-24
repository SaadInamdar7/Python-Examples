# {Key: Value , Key: Value} Normal Dictionary

# {Key1: [list], Key2: {Dict}}

# [{
# Key:[List],
# Key2:{Dict},
# }
# {
#     Key: Value,
#     Key2: Value,
# }]

# Nesting

capitals = {
    "France": "Paris",
    "Germany": "Berlin",
}

# Nesting a list in a Dictionary

travel_log = {
    "France": ["Paris", "Lille", "Dijon"],
    "Germany": ["Berlin", "Hamberg", "Stuttgart"]
}

# Nesting dictionary in a dictionary

travel_log = {
    "France": {"cities_visited": ["Paris", "Lille", "Dijon"], "total_visits": 12},
    "Germany": {"cities_vistied": ["Berlin", "Hamberg", "Stuttgart"], "total_visits": 5},
}

# Inside a list having multiple dictionaries with list

travel_log = [
    {
        "country": "France", 
        "cities_visited": ["Paris", "Lille", "Dijon"], 
        "total_visits": 12
    },
    {
        "country": "Germany", 
        "cities_vistied": ["Berlin", "Hamberg", "Stuttgart"], 
        "total_visits": 5
    },
]

