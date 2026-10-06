import random # use randint this to generate number


def play_rock_paper_scissors():
    """
    Write a Rock-Paper-Scissors program against the computer. 
    The game should continue until the user wins or quits. 
    Computer will randomly choose one of the choices and user will enter 
    their choice. If user wins, or enter “quit” the game will end. If user 
    loses or ties, the user will play again.
    """
    choices_lst = ["Rock","Paper","Scissor"]
    while True:
        user_input = input("Enter your choice (0 for Rock, 1 for Paper, 2 for Scissor) or type 'quit': ").strip().lower()
        if user_input == "quit":
            print("Thanks for playing")
            return None

        if user_input not in ['0', '1', '2']:
            print("Invalid input")
            continue

        user_choice = int(user_input)

        computer_choice = random.randint(0, 2)
        print(f"You choose : {choices_lst[user_choice]}")
        print(f"Computer choose : {choices_lst[computer_choice]}")

        if user_choice == computer_choice:
            print("Tie, Try again")
        elif (user_choice - computer_choice)%3 == 1:
            print("You win")
            return None
        else:
            print("You lose, Try again")

play_rock_paper_scissors()