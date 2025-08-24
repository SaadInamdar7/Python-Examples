names_string = input("how many guests are you today?\nPlease provide your names\n")

names = names_string.split(", ")

import random

num_items = len(names)
random_choice = random.randint(0, num_items - 1)
# -1 due to index starts with 0 and with subtraction we can get all the data from the list
person_who_pays = names[random_choice]

print(person_who_pays + " is going to buy meal today!")

# Angela, Ben, Jenny, Michael, Cloe --Input