import random

def guess_number_game():
    number_to_guess = random.randint(1, 5)
    max_attempts = 3

    for attempt in range(1, max_attempts + 1):
        guess = int(input(f"Attempt {attempt}: Guess the number (1-5): "))

        if guess < 1 or guess > 5:
            print("Invalid guess, try again!")
            continue  # skip invalid guesses

        if guess == number_to_guess:
            print("Congratulations! You guessed it!")
            break  # stop loop if guessed correctly
        else:
            print("Wrong guess!")

    else:
        # runs if loop finished without break
        print(f"Sorry! The correct number was {number_to_guess}.")

# Call the function
guess_number_game()
