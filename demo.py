# Simple rock, paper, scissors game
import random

player_input = input("Do you want to continue? Type 'start' to continue or 'exit' to stop: ").lower()
while player_input == "start":
    player_input1 = input("Enter rock, paper or scissors: ").lower()
    option = ['rock', 'paper', 'scissors']
    if player_input1 not in option:
        print("Invalid input! Please enter rock, paper, or scissors.")
    else:
        computer_input = random.choice(option)
        print(f"Computer chose: {computer_input}")
        if player_input1 == computer_input:
            print("It's a tie")
        elif (player_input1 == "rock" and computer_input == "scissors") or \
             (player_input1 == "paper" and computer_input == "rock") or \
             (player_input1 == "scissors" and computer_input == "paper"):
            print("You win!")
        else:
            print("You lose!")
    player_input = input("Do you want to continue? Type 'start' to continue or 'exit' to stop: ").lower()
print("Game Over")