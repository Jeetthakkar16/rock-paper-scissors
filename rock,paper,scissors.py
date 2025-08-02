import random

def rock_paper_scissors():
    print("======= ROCK - PAPER - SCISSORS GAME =======")
    choices = ['rock', 'paper', 'scissors']

    while True:
        user_choice = input("Enter your choice (rock/paper/scissors): ").lower()

        if user_choice not in choices:
            print("Invalid choice. Try again.")
            continue

        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        # Tie
        if user_choice == computer_choice:
            print("It's a tie! Play again.\n")
            continue

        # User wins
        if (user_choice == 'rock' and computer_choice == 'scissors') or \
           (user_choice == 'paper' and computer_choice == 'rock') or \
           (user_choice == 'scissors' and computer_choice == 'paper'):
            print("You win! Play again.\n")
            continue

        # User loses
        else:
            print("You lose! Game over.")
            break


# Run the game
rock_paper_scissors()
