import random

words = ["python", "apple", "school", "computer", "coding",]

secret_word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("================================")
print("       WELCOME TO HANGMAN")
print("=================================")
print("Guess the hidden word!")
print("You have 6 incorrect attempts.")

while incorrect_guesses < max_attempts:

    display_word = ""

    for letter in secret_word:

        if letter in guessed_letters:
            display_word += letter + " "

        else:
            display_word += "_"

    print("\nWord:", display_word)
    print("Incorrect guesses:", incorrect_guesses)
    print("Remaining attempts:", max_attempts - incorrect_guesses)

    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! you won!")
        print("The word was:", secret_word)
        break

        guess =input("Guess a letter:").lower().strip()
        if len(guess)  != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.") 
            continue 

        guessed_letters.append(guess)  

        if guess in secret_word:
           print("Correct guess!")  
    else:
        incorrect_guesses += 1
        print("Wrong guess!")    

if incorrect_guesses == max_attempts: 
    print("\nGame Over!")      
    print("The correct word was:", secret_word)           

print("\nThank you for playing hangman!")