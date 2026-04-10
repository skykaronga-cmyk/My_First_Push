import random

choices = ["rock", "paper", "scissors"]

# computer choice
computer = random.choice(choices)

# user choice
user = input("rock, paper, or scissors").lower()

print("Computer chose:",computer)

# game logic
if user == computer:
    print("It's a tie!")
elif user == "rock" and computer == "scissors":
    print("You win!")
elif user == "paper" and computer == "rock":
    print("You win!")
elif user == "scissors" and computer == "paper":
    print("You win!")
else:
    print("You lose!")