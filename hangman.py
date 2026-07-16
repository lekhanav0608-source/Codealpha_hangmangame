import random
words = ["apple", "python", "school", "computer", "flower"]
word = random.choice(words)

guessed_letters = []
attempts = 6

print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time!")

while attempts > 0:
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts Left:", attempts)

    if "_" not in display:
        print("\nCongratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct Guess!")
    else:
        attempts -= 1
        print("Wrong Guess!")

if attempts == 0:
    print("\nGame Over!")
    print("The correct word was:", word)