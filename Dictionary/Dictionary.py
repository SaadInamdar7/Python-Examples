# {Key: Value} - Format for dictionary 
# e.g. -  {"Bug": "An error in a program that prevents the program from running as expected."}
'''{"Bug": "An error in a program that prevents the program from running as expected.",
"Function": "A piece of code that you can easily call over and over again.",
"Loop": "The action of doing something over and over again."
}'''

programming_dictionary = {
    "Bug": "An error in a program that prevents the program from running as expected.",
    "Function": "A piece of code that you can easily call over and over again.",
    "Loop": "The action of doing something over and over again."
}

print(programming_dictionary["Bug"]) # Output = An error in a program that prevents the program from running as expected.

# Adding new items into your dictionary

programming_dictionary["AWS"] = "A Cloud Platform provided by Amazon."

print(programming_dictionary) #Output = {'Bug': 'An error in a program that prevents the program from running as expected.', 
#     'Function': 'A piece of code that you can easily call over and over again.', 
#     'Loop': 'The action of doing something over and over again.', 
#     'AWS': 'A Cloud Platform provided by Amazon.'
# }

# Create an empty dictionary
empty_dictionary = {}
# Add data onto your empty dictionary
empty_dictionary["Key"] = "Value"

# Wipe an existing dictionary
programming_dictionary = {}
print(programming_dictionary) # Output = {}

# Edit an item in a dictionary
programming_dictionary["Bug"] = "A Fucking Bug"
print(programming_dictionary) # Output = {'Bug': 'A Fucking Bug', 
#     'Function': 'A piece of code that you can easily call over and over again.', 
#     'Loop': 'The action of doing something over and over again.', 
#     'AWS': 'A Cloud Platform provided by Amazon.'
# }

# Loop through a dictionary
for i in programming_dictionary:
    print(i)
# Output = Bug, Function, Loop, AWS

for i in programming_dictionary:
    print(i)
    print(programming_dictionary[i])
# Output = 
# Bug
# An error in a program that prevents the program from running as expected.
# Function
# A piece of code that you can easily call over and over again.
# Loop
# The action of doing something over and over again.
# AWS
# A Cloud Platform provided by Amazon.

for i in programming_dictionary:
    print(programming_dictionary[i])
# Output = 
# An error in a program that prevents the program from running as expected.
# A piece of code that you can easily call over and over again.
# The action of doing something over and over again.
# A Cloud Platform provided by Amazon.

