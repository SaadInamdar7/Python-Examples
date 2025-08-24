# if/elif/else normal statement to verify one condition

# if condition1:
#     do A 
# elif condition2:
#     do B 
# else:
#     do C 

# In order to check multiple conditions in if/elif/else statement we can provide it as follows
# Multiple if 

# if condition1:
#     do A 
# if condition2:
#     do B 
# if condition3:
#     do C 
#  In the above code even though the condition is met every line of code will be executed nonetheless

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
    else:
        bill = 12
        print("Please pay $12.")
    
    photo = input("Do you want a photo taken? Y or N - \n")
    if photo == "Y":
        # Add $3 to the bill for photo
        bill += 3 # the following means that bill = bill + 3 
        print(f"Please pay ${bill}.")
else:
    print("Fuck off!")