
import random
import re
from collections import Counter


# PART 1: NUMBER GUESSING GAME
def number_guessing_game():

    print("\n--- Number Guessing Game ---")

    secret_number = random.randint(1, 100)
    attempts = 0

    print("I have selected a number between 1 and 100.")

    while True:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")

            elif guess > secret_number:
                print("Too high! Try again.")

            else:
                score = max(0, 100 - (attempts - 1) * 10)

                print("\nCongratulations! You guessed correctly.")
                print("Secret number:", secret_number)
                print("Total attempts:", attempts)
                print("Your score:", score)
                break

        except ValueError:
            print("Invalid input! Enter a whole number.")


# PART 2: WORD COUNTER
def word_counter():

    print("\n--- Word Counter ---")

    filename = input("Enter text file name (e.g. sample.txt): ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        # Extract words and ignore punctuation
        words = re.findall(r"\b[\w']+\b", text.lower())

        total_words = len(words)
        total_characters = len(text)
        frequency = Counter(words)

        print("\n--- Text Analysis ---")
        print("Total words:", total_words)
        print("Total characters:", total_characters)
        print("Unique words:", len(frequency))

        print("\nWord Frequency:")

        for word, count in frequency.most_common():
            print(word, ":", count)

    except FileNotFoundError:
        print("Error: File not found!")

    except UnicodeDecodeError:
        print("Error: Unable to read this text file.")


# MAIN MENU
while True:

    print("\n==============================")
    print(" PROJECT 02")
    print("==============================")

    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ")

    if choice == "1":
        number_guessing_game()

    elif choice == "2":
        word_counter()

    elif choice == "3":
        print("Thank you for using Project 02!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
