import random

word_bank = [
    ("standup", "Every morning, our fifteen-minute ____ meeting lasts until lunch."),
    ("syntax", "One missing bracket, and Python hits me with a ____ error."),
    ("debug", "I spent four hours trying to ____ my code. Turns out I was missing comma."),
    ("deploy", "It's Friday at 5pm, definitely the best time to ____ new code."),
    ("bandwidth", "Sorry boss, I can't take on more work. I just don't have the ____."),
    ("meeting", "That ninety-minute ____ could have been an email."),
    ("deadline", "Of course we'll hit the ____, no problem!"),
]

# 1. Loop for 5 rounds
for round_num in range(1, 6):
    print(f"\n--- Round {round_num} of 5 ---")

    word, hint = random.choice(word_bank)
    letters = list(word)
    random.shuffle(letters)
    scrambled_word = "".join(letters).upper()

    print(f"Scrambled: {scrambled_word}")

    # Ask for input and check for 'quit' immediately
    guess = input("Guess the word (or 'hint', 'skip', 'quit'): ").strip().lower()

    if guess == "quit":
        print("Thanks for playing! Goodbye.")
        break  # Exit the loop entirely

    # 3. Handle hint
    if guess == "hint":
        print(f"\n💡 Hint: {hint}")
        guess = input("Your guess (or 'skip'): ").strip().lower()

    # Final result check
    if guess == "skip":
        print(f"Skipped! The word was '{word}'.")
    elif guess == word:
        print("✅ Correct!")
    else:
        print(f"❌ Sorry, the word was '{word}'.")

print("\nGame Over.")