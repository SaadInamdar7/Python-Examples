student_scores = input().split()
print(student_scores)
for n in range(0,  len(student_scores)):
    student_scores[n] = int(student_scores[n])
# if we dont use [n] on the above student score would give the print as  - 
# ['156', '178', '165', '171', '187']
# ['156', '178', '165', '171', '187']
# ['156', '178', '165', '171', '187']
# ['156', '178', '165', '171', '187']
# ['156', '178', '165', '171', '187']
# ['156', '178', '165', '171', '187']

# if we use student_score[n] with it would give the print output as -
# 156
# 178
# 165
# 171
# 187

# My tested logic 
highest_score = student_scores[0] 
for i in student_scores:
    if i > highest_score:
        highest_score = i
print(f"highest score {highest_score}")

# highest_score = 0
# for score in student_scores:
#     if score > highest_score:
#         highest_score = score

# print(f"highest score {highest_score}")