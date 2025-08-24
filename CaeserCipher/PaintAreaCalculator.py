import math

def paint_calc(height, width, cover):
    num_cans = (height * width) / coverage
    round_up = math.ceil(num_cans)
    print(f"You'll need {round_up} cans of paint")

test_h = int(input("What is you wall height?\n"))
test_w = int(input("Width of your wall?\n"))
coverage = 5
paint_calc(height=test_h, width=test_w, cover=coverage)