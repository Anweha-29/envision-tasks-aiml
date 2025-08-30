import random

def display_instructions():
    print("Welcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 100.")
    print("Try to guess it in as few attempts as possible.")
    print("After each guess, I'll tell you if your guess is too high or too low.")
    print("Type 'exit' at any time to quit the game.")
    print()

def get_user_guess():
    while True:
        guess = input("Enter your guess (1-100): ")
        if guess.lower() == 'exit':
            return 'exit'
        if guess.isdigit():
            num = int(guess)
            if 1 <= num <= 100:
                return num
            else:
                print("Please enter a number between 1 and 100.")
        else:
            print("Invalid input. Please enter a number or 'exit'.")

def play_game():
    number = random.randint(1, 100)
    attempts = 0
    while True:
        guess = get_user_guess()
        if guess == 'exit':
            print("You chose to exit the game. Goodbye!")
            return False
        attempts += 1
        if guess < number:
            print("Too Low!")
        elif guess > number:
            print("Too High!")
        else:
            print(f"Congratulations! You guessed the number in {attempts} attempts.")
            return True

def main():
    display_instructions()
    while True:
        result = play_game()
        if not result:
            break
        again = input("Do you want to play again? (yes/no): ").strip().lower()
        if again != 'yes':
            print("Thank you for playing! Goodbye!")
            break
        print()

if __name__ == "__main__":
    main()
