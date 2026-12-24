import random
from words import words
import string

def get_valid_word(words):
    word = random.choice(words)
    while '-' in words or ' ' in words:
        word = random.choice(words)

    return word

def hangman():
    word = get_valid_word(words)
    word_letters = set(word)
    alphabet = set(string.ascii_uppercase)
    used_letters = set()

    while len(word_letters) > 0:
        # iterate it with the letters user typed the letters

        print("You have used these letters: ", ' '.join(used_letters)) #letters used
        word_list = [letter if letter in used_letters else '_' for letter in word]
        # what the current word guessed is
        print("Current word: ", ' '.join(word_list))  

        user_letter = input('Guess a letter: ').upper()
        if user_letter in alphabet - used_letters:
            used_letters.add(user_letter)
            if user_letter in word_letters:
                word_letters.remove(user_letter)

        elif user_letter in used_letters:
            print("You have already guessed the letter, so use another word: ")

        else:
            print("Invalid word Character or Word not in the list. ")

hangman()

user_input = input('Type Something: ')
print(user_input)
# user_input = input('Type Something: ')
# print(user_input)
