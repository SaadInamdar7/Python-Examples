from art import calculator

print(calculator)

# Calculator

# Add
def add(n1, n2):
    return n1 + n2

# Subtract
def subtract(n1, n2):
    return n1 - n2

# Multiply
def multiply(n1, n2):
    return n1 * n2

# Divide
def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

# num1 = int(input("What's the first number?: "))

# for symbol in operations:
#     print(symbol)
# operation_symbol = input("Pick an operation from the line above: ")
# num2 = int(input("What's the second number?: "))

# # my used code which works as expected
# # if operation_symbol == "+":
# #     answer = add(num1, num2)
# # elif operation_symbol == "-":
# #     answer = subtract(num1, num2)
# # elif operation_symbol == "*":
# #     answer = multiply(num1, num2)
# # else:
# #     answer = divide(num1, num2)

# # another method
# calculation_function = operations[operation_symbol]
# first_answer = calculation_function(num1, num2)

# print(f"{num1} {operation_symbol} {num2} = {first_answer}")

# operation_symbol = input("Pick an operation from the line above: ")
# num3 = int(input("What's the third number?: "))
# calculation_function = operations[operation_symbol]
# second_answer = calculation_function(calculation_function(num1, num2), num3)

# print(f"{first_answer} {operation_symbol} {num3} = {second_answer}")


# optimisation the above code 
def calculator_func():
    num1 = float(input("What's the first number?: "))
    for symbol in operations:
        print(symbol)
    should_continue = True

    while should_continue:    
        operation_symbol = input("Pick an operation from the line above: ")
        num2 = float(input("What's the second number?: "))
        calculation_function = operations[operation_symbol]
        answer = calculation_function(num1, num2)

        print(f"{num1} {operation_symbol} {num2} = {answer}")

        if input(f"Type 'y' to continue calculating with {answer}, or type 'n' to exit: ") == "y":
            num1 = answer
        else:
            should_continue = False
            calculator_func()

calculator_func()

    # operation_symbol = input("Pick an operation from the line above: ")
    # num3 = int(input("What's the third number?: "))
    # calculation_function = operations[operation_symbol]
    # second_answer = calculation_function(calculation_function(num1, num2), num3)

    # print(f"{first_answer} {operation_symbol} {num3} = {second_answer}")   







