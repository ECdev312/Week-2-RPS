import random

# User input
user_choice = input("Enter rock, paper, or scissors: ").lower()

# input validation
options = ["rock", "paper", "scissors"]
if user_choice not in options:
    print("Invalid choice. Please choose rock, paper, or scissors.")
    exit()

# Computer choice
computer_choice = random.choice(options)

#Output
print(f"You chose: {user_choice}, Computer chose: {computer_choice}")

#Game logic
if user_choice == computer_choice:
    print("It's a tie!")
elif (user_choice == "rock" and computer_choice == "scissors") or \
     (user_choice == "paper" and computer_choice == "rock") or \
     (user_choice == "scissors" and computer_choice == "paper"):
    print("You win!")
else:
    print("Computer wins!")
    






