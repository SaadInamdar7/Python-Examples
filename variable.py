# Variables are assigning of the python executable in order to call it later into other code snippets, you can call it naming something.
##name = (input("What is your name = "))
##print(name)

##name = input("What is your name?")
##lenght = len(name)
##print(lenght)

#  The below code signifies on how to switch variable values of a and b in the given output 
a = input()
b = input()
# by creating a temprory variable 'c' we are able to store the value and simultaneously switch the values accordingly
c = a
a = b
b = c
##Input
# a = One for All
# b = All for one
# print("a: " + a)
# print("b: " + b)
print(f"a: {a}")
print(f"b: {b}")
#Output
# a = All for One
# b = One for All

## we can't have a space in naming a variable we have to use '_' inoder to introduce seperation i.e. user_name = len(n) 
## Length1 = len(n) => Correct
## 1Length = len(n) => Incorrect leading into SyntaxError: Invalid syntax

