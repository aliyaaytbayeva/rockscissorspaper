import random

choices = ["rock", "paper", "scissors"]
computer_choice = random.choice(choices)

print("Computer chose: ", computer_choice)
player_choice = input("Choose rock, scissors, or paper: ")
print ("Player chose: ", player_choice)
if player_choice == computer_choice:
    print("it's a tie")
elif (player_choice == "rock" and computer_choice == "scissors") or (player_choice == "scissors"and computer_choice == "paper") or (player_choice == "paper" and computer_choice == "rock"):
    print ("you win")
else:
    print ("computer wins")