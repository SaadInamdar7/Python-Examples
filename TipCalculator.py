print("Welcome to the tip calculator!")
#  taking and converting the input data
total_bill = float(input("What was the total bill? $\n"))

#  taking and converting the input data
tip = int(input("How much tip would you like to give? 10, 12, or 15?\n"))

#  taking and converting the input data
split = int(input("How many people to split the bill?\n"))

# another approach for final calculation
# total_tip = total_bill*(tip/100)
# final_amount = total_bill+total_tip
# # rounding the bill upto two decimal places
# final_split = round(final_amount/split, 2)

# better approach
final_amount = total_bill*(tip/100) + total_bill
splitting = (final_amount/split)
final_split = round(splitting, 2)
# final output won't round up 0 for two decimal places i.e. 33.6 which originally should be 33.60
# for this we use format which converts "splitting" variable which is a float into a string and the string is abiding by the format {:.2f}
final_split = "{:.2f}".format(splitting)

print(f"Each person should pay: ${final_split}")