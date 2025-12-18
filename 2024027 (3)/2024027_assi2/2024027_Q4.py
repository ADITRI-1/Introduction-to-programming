import random
word_list = ["above", "acute", "alive", "alone", "angry", "aware", "awful", "basic", "black", "blind","brave", "brief", "broad", "brown", "cheap", "chief", "civil", "clean", "clear", "close","crazy", "daily", "dirty", "early", "empty", "equal", "exact", "extra", "faint", "false","fifth", "final", "first", "fresh", "front", "funny", "giant", "grand", "great", "green","gross", "happy", "harsh", "heavy", "human", "ideal", "inner", "joint"]
def select_random_word():
    random_index = random.randint(0, len(word_list) - 1)
    return word_list[random_index]
def evaluate_guess(required, guess):
    corr_positioned = ""
    present = set()
    for i in range(5):
        if guess[i] == required[i]:
            corr_positioned += guess[i]
        else:
            corr_positioned += "-"
            if guess[i] in required:
                present.add(guess[i])
    return corr_positioned, present
def valid_guess():
    while True:
        guess = input("GUESS: ").strip().lower()
        if len(guess) == 5 and guess.isalpha():
            return guess
        print("Incorrect guess. Please enter a valid 5-letter word.")
def play_game():
    required = select_random_word()
    attempts = 6
    for attempt in range(1, attempts + 1):
        guess = valid_guess()
        if guess == required:
            print("Correct guess!")
            break
        correct_positions, other_present = evaluate_guess(required, guess)
        print(f"Correct characters in correct positions: {correct_positions}")
        if other_present:
            print(f"Correct characters in wrong positions: {', '.join(other_present)}")
        if attempt == attempts:
            print(f"Oops! The correct word was: {required}")
play_game()
def test():
    assert select_random_word() in word_list
test()


