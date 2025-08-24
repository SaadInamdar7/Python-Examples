print("Thank you for choosing Python Pizza Deliveries!")
size = input("What size of pizza would you like? S, M, or L?\n")
add_pepperoni = input("Do you want pepperoni? Y or N\n")
extra_cheese = input("Do you want extra cheese? Y or N\n")

# My code syntax
if size == "S":
    small_pizza_bill = 15
    if add_pepperoni == "Y":
        small_pizza_bill += 2
    if extra_cheese == "Y":
        small_pizza_bill += 1
    print(f"Your total bill is ${small_pizza_bill}")
if size == "M":
    medium_pizza_bill = 20
    if add_pepperoni == "Y":
        medium_pizza_bill += 3
    if extra_cheese == "Y":
        medium_pizza_bill += 1
    print(f"Your total bill is ${medium_pizza_bill}")
if size == "L":
    large_pizza_bill = 25
    if add_pepperoni == "Y":
        large_pizza_bill += 3
    if extra_cheese == "Y":
        large_pizza_bill += 1
    print(f"Your total bill is ${large_pizza_bill}")
else:
    print("Why the fuck are you even here")

# Another way
# bill = 0
# if size == "S":
#     bill += 15
# elif size == "M":
#     bill += 20
# else:
#     bill += 25

# if add_pepperoni == "Y":
#     if size == "S":
#         bill += 2
#     else:
#         bill += 3

# if extra_cheese == "Y":
#     bill += 1

# print(f"Your total bill is ${bill}.")
