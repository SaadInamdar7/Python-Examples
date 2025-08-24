# for fizz in range(0, 101):
#     if fizz % 3 == 0:
#         print("Fizz")
#     if fizz % 5 == 0:
#         print("Buzz")
#     if fizz % 3 and fizz % 5 == 0:
#         print("FizzBuzz")
#     else:
#         print(fizz)


target = 100
for number in range (1, target + 1):
    if number % 3 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)