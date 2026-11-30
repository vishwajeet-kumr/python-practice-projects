import random


def user_guess(x):
    random_number = random.randint(1, x)
    user_guess = 0

    while user_guess != random_number:
        user_guess = int(input(f"Guess a number between 1 and {x}: -> "))
        if user_guess < random_number:
            print("Sorry, your guess is too low.")
        elif user_guess > random_number:
            print("Sorry, Your guess is too high.")

    print(f"Congrats, You guessed the correct number {random_number}")


def computer_guess(x):
    low = 1
    high = x
    feedback = ""
    guess = 0
    while feedback != "c":
        if low != high:
            guess = random.randint(low, high)
        else:
            guess = low
        feedback = input(f"is {guess} too High(H) or too Low(L) or Correct(C)?").lower()
        if feedback == "h":
            high = guess - 1
        elif feedback == "l":
            low = guess + 1


    print(f"Yay!!, You have guessed the correct Number - {guess}.")

computer_guess(10)
