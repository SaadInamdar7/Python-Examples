# def greet():
#     print("This is a test")
#     print("calling a function")
#     print("checking")

# greet()

# def my_function(variable)

# something = 123
#      ^       ^
# Parameter  argument
# def my_function(Parameter) when defining  parameter is name of data
# my_function(argument/data) when calling   argument is the actual value 

# def func(something):
#     if something == 123:
#         print("true")
#     else:
#         print("false")
# func(123) #=> true
# func(456) #=> false


# def func(something):
#     if something == 123:
#         something *= 2
#     else:
#         something -= 10
#     print(something)
# func(123) 
# func(456) 

# def greet_with_name(name):
#     print(f"Hello {name}")
#     print(f"How do you do {name}?")

# greet_with_name("saad")
# output => 
# Hello saad
# How do you do saad?

def greet_with(name, location):
    print(f"Hello {name}!")
    print(f"What is it like in {location}?")

# greet_with("Sameer", "Jannat") # Normal calling of argument for function 
greet_with(name="Sameer", location="Jannat") # Positional argument for function
# =>
# Hello Sameer!
# What is it like in Jannat?

# Positional arguments

# def my_function(a, b, c):
#     do this with a 
#     then do this with b
#     finally do this with c

# my_function(1, 2, 3)
# also my_function(a=1, b=2, c=3) it can also be my_function(c=3, a=1, b=2)

