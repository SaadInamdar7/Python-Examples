# Primitive data type
# String
print("hello"[0])
# The method of pulling out a particular element from a string is called subscript

# Integer
# ("") donates that the following is an string
print(123 + 345)
# (_) denotes to comma and the code takes it as one where the below code snippet output would be '123456789'
print(123_456_789)

# Float

# Float is a data which has a floating point number i.e. 3.14 is a float data type

# Boolean data type only has two values => True or False

num_char = len(input("what is your name?\n"))
print("Your name has" + num_char + " charachters.") # => Worng method TypeError: can only concatenate str (not "int") to SyntaxWarning

# using type to identify the variable class type
print(type(num_char)) # => to check the class of the variable

# In order to change the data type of any variable you can do as follows - 

new_num_char = str(num_char)
print(f"The result of your input is {new_num_char}")

a = float(123)
print(type(a)) # => <class, float>

print(70 + float("100.5")) # => Output 170.5

print(str(70) + str(1798)) # => output 701798

two_digit_number = input()

first_digit = int(two_digit_number[0])

second_digit = int(two_digit_number[1])
# Add two integers together
print(first_digit + second_digit)