age = input()

current_age = int(age)

remaining_years = 90 - current_age  

# print(remaining_years) => Checking the partial output
# Converting into remaining weeks
remaining_weeks = remaining_years * 52

#  printing using f-string where we used the variable of the calculation
print(f"You have {remaining_weeks} weeks left")
