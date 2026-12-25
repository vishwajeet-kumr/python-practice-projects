import random


def play():
    user = input("Choose 'r' for Rock, 'p' for Paper and 's' for Scissors\n").lower()
    computer = random.choice(["r", "p", "s"])

    if user == computer:
        return "It's is Tie"
    if is_win(user, computer):
        return "You Won"

    return "You Lost"


def is_win(player, opponent):
    # r>s, p>r, s>p
    if (
        (player == "r" and opponent == "s")
        or (player == "p" and opponent == "r")
        or (player == "s" and opponent == "p")
    ):
        return True


print(play())
