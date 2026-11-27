
import random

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

choices = [rock, scissors, paper]

user_choose = input(
    "What do you choose? Type 0 for Rock, "
    "1 for Scissors, 2 for Paper: "
)

if user_choose not in ["0", "1", "2"]:
    print("Wrong choice! Try again.")

else:
    user_choose = int(user_choose)

    print("You chose:")
    print(choices[user_choose])

    computer_choice = random.randint(0, 2)

    print("Computer chose:")
    print(choices[computer_choice])

    if user_choose == computer_choice:
        print("Draw!")

    elif (user_choose == 0 and computer_choice == 1) or \
         (user_choose == 1 and computer_choice == 2) or \
         (user_choose == 2 and computer_choice == 0):
        print("You win!")

    else:
        print("Computer wins!")
