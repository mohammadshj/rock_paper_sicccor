import random

class RockPaperScissors:
    def __init__(self):
        self.valid_choices =['rock', 'paper', 'scissors']
        self.user_score = 0
        self.computer_score = 0

    def input(self):
        """
        this function takes the user's choice as input and validates it.
        """
        user_choice = input("Enter your choice (rock, paper, scissors): ")
        if user_choice not in self.valid_choices:
            raise ValueError("Invalid choice. Please choose 'rock', 'paper', or 'scissors'.")
        return user_choice

    def computer_choice(self):
        """
        this function generates a random choice for the computer.
        """
        rand_choice = random.choice(self.valid_choices)
        return rand_choice

    def compare_choices(self,rand_choice, user_choice):
        """
        this function compares the user's choice with the computer's choice and determines the winner.
        """
        if user_choice  == rand_choice:
            return "It's a tie!"
        elif user_choice == "rock" and rand_choice == "paper" or user_choice == "paper" and rand_choice == "scissors" or user_choice == "scissors" and rand_choice == "rock":
            self.computer_score += 1
            return "you lost!"
        else:
            self.user_score += 1
            return "you won!"

if __name__ == "__main__":
    game_1 = RockPaperScissors()
    while True:
        user_choice = game_1.input()
        print(f"Your choice: {user_choice}")
        rand_choice = game_1.computer_choice()
        print(f"Computer choice: {rand_choice}")
        result = game_1.compare_choices(rand_choice, user_choice)
        print(result)
        print(f"you : {game_1.user_score} / computer : {game_1.computer_score}")

