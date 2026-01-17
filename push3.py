
import random

def guess_the_number():
    """A simple number guessing game"""
    secret_number = random.randint(1, 10)
    attempts = 0
    
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 10.")
    
    while True:
        try:
            guess = int(input("\nGuess the number: "))
            attempts += 1
            
            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"🎉 You got it! The number was {secret_number}.")
                print(f"It took you {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid number!")
            print("Hint: The number is between 1 and 10.")

if __name__ == "__main__":
    guess_the_number()
