# Nested conditions nested if and elif statements

# if condition:
#     if anothercondition:
#         do this
#     else:
#         do this
# else:
#     do this

print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height>=120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age < 12:
        print("Please pay $5")
    elif age <=18:
        print("Please pay $7")
    else:
        print("Please pay $12.")
else:
    print("Fuck off!")

# By above usage we can use as many elif's we want inside an if and else statement