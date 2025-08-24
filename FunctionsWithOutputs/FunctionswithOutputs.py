# def my_function():
#     result = 3*2
#     return result

# output = my_function()
# print(output)
# Output - 6

length = len()

# Functions with Outputs

def format_name(f_name, l_name):
    # Doc string to provide more context over the function created. Always use (""" text """)
    """Take a first and last name and format it 
    to return the title case version of the name. """
    if f_name == "" or l_name == "":
        return "You didn't provide valid inputs."
    first = f_name.title()
    last = l_name.title()
    final = first + ' ' + last
    # print(final)
    return final



# format_name("sAAd", "inaMDAR") - works with print 

# Using return
format_final = format_name(input("what is your first name\n"), input("What is your last name\n"))
print(format_final)
# if the inputs are null the output would be null due to return function

