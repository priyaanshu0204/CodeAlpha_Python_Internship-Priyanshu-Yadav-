import random
 
def get_hangman_art(wrong_guesses):
    """Returns ASCII art based on number of wrong guesses."""
    stages = [
        # 0 wrong guesses
        """
          -----
          |   |
              |
              |
              |
              |
        =========
        """,
        # 1 wrong guess
        """
          -----
          |   |
          O   |
              |
              |
              |
        =========
        """,
        # 2 wrong guesses
        """
          -----
          |   |
          O   |
          |   |
              |
              |
        =========
        """,
        # 3 wrong guesses
        """
          -----
          |   |
          O   |
         /|   |
              |
              |
        =========
        """,
        # 4 wrong guesses
        """
          -----
          |   |
          O   |
         /|\\  |
              |
              |
        =========
        """,
        # 5 wrong guesses
        """
          -----
          |   |
          O   |
         /|\\  |
         /    |
              |
        =========
        """,
        # 6 wrong guesses — GAME OVER
        """
          -----
          |   |
          O   |
         /|\\  |
         / \\  |
              |
        =========
        """
    ]
    return stages[wrong_guesses]
 
 
def play_hangman():
    """Main function to play the Hangman game."""
 
    # List of 5 predefined words
    word_list = ["python", "coding", "laptop", "rocket", "mango"]
 
    # Pick a random word
    secret_word = random.choice(word_list)
 
    # Track guessed letters and wrong guesses
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6
 
    print("=" * 40)
    print("       Welcome to HANGMAN! 🎮")
    print("    Guess the word one letter at a time.")
    print(f"       You have {max_wrong} wrong guesses allowed.")
    print("=" * 40)
    print()
 
    # Keep playing until win or lose
    while wrong_guesses < max_wrong:
 
        # Show the hangman drawing
        print(get_hangman_art(wrong_guesses))
 
        # Show the word with blanks for unguessed letters
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
 
        print(f"  Word:  {display_word}")
        print(f"  Wrong guesses left: {max_wrong - wrong_guesses}")
        print(f"  Letters guessed: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        print()
 
        # Check if the player has won
        if "_" not in display_word:
            print("🎉 Congratulations! You guessed the word correctly!")
            print(f"   The word was: {secret_word.upper()}")
            break
 
        # Ask for a letter guess
        guess = input("  Enter a letter: ").lower().strip()
 
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("  ⚠️  Please enter a single letter only!\n")
            continue
 
        if guess in guessed_letters:
            print(f"  ⚠️  You already guessed '{guess}'. Try a different letter!\n")
            continue
 
        # Add to guessed letters
        guessed_letters.append(guess)
 
        # Check if guess is correct or wrong
        if guess in secret_word:
            print(f"  ✅ Nice! '{guess}' is in the word!\n")
        else:
            wrong_guesses += 1
            print(f"  ❌ '{guess}' is NOT in the word. Wrong guess #{wrong_guesses}\n")
 
    # If loop ended without winning
    else:
        print(get_hangman_art(wrong_guesses))
        print("💀 Game Over! You ran out of guesses.")
        print(f"   The word was: {secret_word.upper()}")
 
    # Ask to play again
    print()
    play_again = input("  Play again? (yes / no): ").lower().strip()
    if play_again in ["yes", "y"]:
        play_hangman()
    else:
        print("\n  Thanks for playing Hangman! Goodbye! 👋")
 
 
# Run the game
if __name__ == "__main__":
    play_hangman()