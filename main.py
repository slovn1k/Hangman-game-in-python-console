import random
from hangman_art import logo, stages
from hangman_words import word_list

print(logo)

chosen_word = random.choice(word_list)
print(f"Psst, the solution is {chosen_word}")
len_chosen_word = len(chosen_word)
lives = 6

display = []
for i in range(0, len_chosen_word):
    display.append('_')

end_of_game = False

while not end_of_game:
    guess = input("Guess a letter:\n").lower()

    if guess in display:
        print(f"The letter is already used: {guess}")

    for position in range(len_chosen_word):
        letter = chosen_word[position]
        if guess == letter:
            display[position] = letter

    if guess not in chosen_word:
        print(f"The letter is not in the word: {guess}")
        lives -= 1

    print(stages[lives])
    print(display)

    if "_" not in display:
        end_of_game = True
        print("You win!")
    elif lives == 0:
        end_of_game = True
        print(stages[lives])
        print("You lose :(")
