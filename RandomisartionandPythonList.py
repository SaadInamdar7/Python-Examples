# Randomisation is to introduce random choices as input and create random output for random input
import random
import Module
random_integer = random.randint(1, 100)
print(random_integer)

# module is a code which we try to import the functionality of a code written which would save us the amount of writing the code from scrath and directly use the functionality by importing the module
# main.py in any module is the code of the module which gets executed whenever we invoke the module function

print(Module.pi)

# print(module file name.variable name)

random_float = random.random() * 5
print(random_float)

love_score = random.randint(1, 100)
print(f"Your love score is {love_score}")

