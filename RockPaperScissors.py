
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
---'    ____)____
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

computer_choice = random.randint(0, 2)
player_choice = int(input('What do you choose: rock, paper, or scissors? Type "0" for rock, "1" for paper or "2" for scissors:'))

def result_show():
    print(game_images[computer_choice])
    print("Computer chose ")
    print(game_images[player_choice])
    print("Player chose ")


if player_choice >= 3 or player_choice < 0:
    print("Invalid Choice! Choose from 0, 1, or 2.")
elif player_choice == 2 and computer_choice == 0:
    result_show()
    print("You Lose!")
elif player_choice == 0 and computer_choice == 2:
    result_show()
    print("You Win!")
elif player_choice == computer_choice:
    result_show()
    print("Draw!")
elif player_choice > computer_choice:
    result_show()
    print("You Win!")
else:
    result_show()
    print("You Lose!")
