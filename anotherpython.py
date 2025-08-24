#testing something at my end

my_string = "Python"
x = 0

for i in my_string:
    x = x + 1
    print(my_string[0:x])

x = len(my_string)  # Resetting x to the length of the string for the second loop

for i in my_string:
    x = x - 1
    print(my_string[0:x])



list = [1,2,3,4,5]
y=0
for y in list:
    y=y-1
    print(list[0:y])