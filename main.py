import random
import string
from collections import Counter

best_score = None

def number_guessing_game():
    global best_score

    secret_number = random.randint(1, 100)
    attempts = 10
    score = 100

    print("\n===== NUMBER GUESSING GAME =====")
    print("I have selected a number between 1 and 100.")
    print("You have 10 attempts to guess it.")

    while attempts > 0:
        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts -= 1

            if guess == secret_number:
                print("Correct! You guessed the number.")
                print("Your score:", score)

                if best_score is None or score > best_score:
                    best_score = score
                    print("New best score!")

                break

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            else:
                print("Too high! Try a lower number.")

            score -= 10
            print("Attempts remaining:", attempts)

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    if attempts == 0:
        print("\nGame over! You ran out of attempts.")
        print("The correct number was:", secret_number)
        print("Your score: 0")

    if best_score is not None:
        print("Best score:", best_score)

def count_words():
    print("\n===== WORD COUNTER =====")

    try:
        with open("sample.txt", "r", encoding="utf-8") as file:
            text = file.read()

        text = text.lower()
        text = text.translate(str.maketrans("", "", string.punctuation))

        words = text.split()
        word_count = Counter(words)

        print("\nTotal words:", len(words))
        print("Unique words:", len(word_count))

        print("\nTop 10 Most Frequent Words")
        print("--------------------------")
        print("Word             Count")

        for word, count in word_count.most_common(10):
            print(f"{word:<16} {count}")

    except FileNotFoundError:
        print("Error: sample.txt file not found.")
        print("Please keep sample.txt in the project folder.")

def main():
    while True:
        print("\n===== MAIN MENU =====")
        print("1. Play Number Guessing Game")
        print("2. Count Words in File")
        print("3. Quit")

        choice = input("\nEnter your choice (1-3): ")

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            count_words()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")

main()
