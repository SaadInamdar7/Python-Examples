# general if an else conition
# if condition:
#     do this 
# else:
#     do this 

# Logical Operators are 
# A and B => If a is 12 so if a>15 and a<13 we get false even though B condiiton is true 
# C or D  => If a is 12 so if a>15 and a<13 we get true as or statement only needs one con dition  met
# not E => reverses if a = false and we give not a = false then a becomes true

print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0
if height>=120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age < 12:
        bill = 5
        print("Please pay $5")
    elif age <=18:
        bill = 7
        print("Please pay $7")
    elif age >=  45 and age <= 55:
        print("Everything is going to br ok, Have a free ride on the house!")
    else:
        bill = 12
        print("Please pay $12.")
    photo = input("Do you want a photo taken? Y or N - \n")
    if photo == "Y" and age>= 55:
        print("Photo taken would be free, Enjoy!")
        # Add $3 to the bill for photo
    else:
        bill += 3 # the following means that bill = bill + 3 
        print(f"Please pay ${bill}.")
else:
    print("Fuck off!")