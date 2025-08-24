import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Wlcone to the PyPassword Generator!")

nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

# Easy level
# fghf^&23
# password = ""

# for char in range(1, nr_letters + 1):
#     password += random.choice(letters)
    
# for char in range(1, nr_symbols + 1 ):
#     password += random.choice(symbols)

# for char in range(1, nr_numbers + 1 ):
#     password += random.choice(numbers)

# print(password)


# Hard level
# g^2jk8&

password = []

for char in range(1, nr_letters + 1):
    password.append(random.choice(letters))
    
for char in range(1, nr_symbols + 1 ):
    password.append(random.choice(symbols))

for char in range(1, nr_numbers + 1 ):
    password.append(random.choice(numbers))

random.shuffle(password)
print(password)

new_password = ""
for char in password:
    new_password += char

print(f"your new passwrod is {new_password}")


# new password generator with sez stuff

words = ["fuck", "felacio", "bdsm", "milf", "taboo", "bondage", "fingering", "licking", "cunt", "hardcore", "master"]
people = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
print("welcome to sex password generator")
nr_words = int(input("how many words?\n"))
nr_people = int(input("how many people?\n"))

password = []

for i in range(1, nr_words + 1):
    password.append(random.choice(words))

for i in range(1, nr_people + 1):
    password.append(random.choice(people))

random.shuffle(password)

fuck_password = ""
for i in password:
    fuck_password += i

print(fuck_password)