height = input()

weight = input()
# Whenever we use input() the input value is always in string type tfor further operations we have to convert the data type to our needs like below
height_new = float(height)

weight_new = int(weight)

bmi = weight_new / (height_new ** 2)
# converting the variable to int as the output should be an whole number
whole_bmi = int(bmi)

print(f"Your BMI Index is: {whole_bmi}")