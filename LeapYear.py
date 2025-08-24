# Input year to check if year is leap year or not
year = int(input())

# if-elif-else condition which i tried but the following logic isn't correct as it print leap year for a non leap yeaer

# if year %  4:
#     print("It is indeed a Leap year")
# elif year % 100:
#     print("It is indeed a Leap Year")
# elif year % 400:
#     print("It is indeed a Leap Year")
# else:
#     print("Not a Leap Year")

# Correct logic

if year % 4 == 0:
    if year % 100 == 0:
        print(year, "is a leap year")
    else:
        if year % 400 == 0:
            print(year, "is a leap year")
        else:
            print(year, "is not a leap year")
else:
    print(year, "is not a leap year")

# Modulo Operation (%) :

# Example 1: Modulo operation
# result = 17 % 5
# print(result)  # Output: 2 (since 17 divided by 5 equals 3 with a remainder of 2)

# In the above example, 17 % 5 returns 2 because when you divide 17 by 5, the quotient is 3 with a remainder of 2.