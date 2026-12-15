import random

# Step 1: Create a list of words
words = ["apple", "python", "computer", "coding", "developer"]

# Step 2: Select a random word
secret_word = random.choice(words)

# Step 3: Hide the letters
display = ["_"] * len(secret_word)

# Step 4: Set attempts and guessed letters
attempts = 6
guessed_letters = []

print("===== WELCOME TO HANGMAN GAME =====")
print("You have 6 attempts to guess the word!")
print("Word:", " ".join(display))

# Step 5: Start the game
while attempts > 0 and "_" in display:

    guess = input("\nGuess a letter: ").lower()

    # Step 6: Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter!")
        continue
    attempts -= 1

    # Step 7: Check duplicate guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        print("Attempts ledt:",attempts)
        continue

    guessed_letters.append(guess)

    # Step 8: Check the guessed letter
    if guess in secret_word:

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess

        print("Correct guess!")

    else:
        attempts -= 1
        print("Wrong guess!")

    # Step 9: Display current progress
    print("Word:", " ".join(display))
    print("Attempts left:", attempts)

# Step 10: Check win or lose
if "_" not in display:
    print("\nCongratulations! You won!")
else:
    print("\nGame over! The word was:", secret_word)

print("Thanks for playing!")
