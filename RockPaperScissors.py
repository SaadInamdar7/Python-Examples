rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game_images = [rock, paper, scissors]
choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors\n"))


if choice >= 3 or choice < 0:
    print("You typed an invalid number, you lose!")
else:   
    print(game_images[choice])
    import random

    computer_choice = random.randint(0, 2)
    print(f"Computer choose:")
    print(game_images[computer_choice])

    if choice == 0 and computer_choice == 2:
        print("You Wins!")
    elif computer_choice == 0 and choice == 2:
        print("You loose")
    elif choice == 1 and computer_choice == 0:
        print("You Win!")
    elif computer_choice > choice:
        print("You Lose!")
    elif choice > computer_choice:
        print("You Win!")
    elif computer_choice == choice:
        print("Its a Draw!")
    elif choice >= 3 or choice < 0:
        print("You typed an invalid number, you lose!")




