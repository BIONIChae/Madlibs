import random

def guess(x):
    random_number = random.randint(1, x)
    guess = 0
    while guess != random_number:
        guess = int(input(f'Guess a number between 1 and {x}: '))
        if guess < random_number:
            print("Guess was too low. Try again!")
        elif guess > random_number:
            print("Guess was too high. Try again!")

    print(f"Congrats! You've guessed {random_number} correctly!")
guess(10)