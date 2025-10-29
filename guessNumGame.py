import random

# Generate a random number between 1 and 100
number_to_guess = random.randint(1, 100)

print("Welcome to 'Guess the Number'!")
print("I have chosen a number between 1 and 100. Can you guess it?")

attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < number_to_guess:
            print("Too low! Try again.")
        elif guess > number_to_guess:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed the number {number_to_guess} in {attempts} attempts.")
            break

    except ValueError:
        print("Please enter a valid number.")
