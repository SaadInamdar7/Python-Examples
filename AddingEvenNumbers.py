target = int(input())

even_sum = 0

# for i in range (2, target + 1, 2):
#     even_sum += i

# print(even_sum)

# or

sum = 0 
for number in range(1, target + 1):
    if number % 2 == 0:
        sum += number
print(sum)
