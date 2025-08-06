import random

words = ['python', 'alpha', 'hangman', 'code', 'intern']
word = random.choice(words)
guessed = ['_'] * len(word)
attempts = 6
guessed_letters = []

while attempts > 0 and '_' in guessed:
    print("\nWord: " + ' '.join(guessed))
    print("Attempts left:", attempts)
    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for idx, letter in enumerate(word):
            if letter == guess:
                guessed[idx] = guess
    else:
        print("Wrong guess.")
        attempts -= 1

if '_' not in guessed:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n❌ Out of attempts! The word was:", word)
