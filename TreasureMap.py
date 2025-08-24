line1 = ["⬜️","⬜️","⬜️"]
line2 = ["⬜️","⬜️","⬜️"]
line3 = ["⬜️","⬜️","⬜️"]
map = [line1, line2, line3]
print("Hiding your treasure! X marks the spot.")
position = input()

letter = position[0].lower()
abc = ["a", "b", "c"]
# index() gives the number for the position we give 
letter_index = abc.index(letter)
number_index = int(position [1]) - 1
map[number_index][letter_index] = "X"
# with nested lists we go from outside to inside 
print(f"{line1}\n{line2}\n{line3}")