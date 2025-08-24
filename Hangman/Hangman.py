import random
from word import word_list
from art import stages, logo
import sys, subprocess

chosen_word = random.choice(word_list)

print(logo)
guess = input("Guess a letter from the word?\n>").lower()
lives = 6
print(f"the solution is {chosen_word}")

display = []
for letter in range(len(chosen_word)):
    display += "_"

end_of_game = False
while not end_of_game:
    guess = input("Guess a letter from the word?\n>").lower()
    if guess in display:
       print(f"You already guessed {guess}")

    for position in range(len(chosen_word)):
        letter = chosen_word[position]
        # print(f"current position: {position}\n Current letter: {letter}\n Guessed letter: {guess}") # to check how the position works
        if letter == guess:
         display[position] = letter
    if guess not in chosen_word:
       print(f"You guessed {guess}, that's not in the word. You loose a life.")
       lives -= 1
       if lives == 0:
          end_of_game = True
          print("you loose")
        
    print(stages[lives])

    # print(display) # o/p => ['_', '_']

    # join all the elements in the list and turn it into string 
    print(f"{' '.join(display)}") # => output _ _ _ _ _
    subprocess.run('clear', shell=True) # => this part of code clears the terminal after an input
    if "_" not in display:
        end_of_game = True
        print("you win")