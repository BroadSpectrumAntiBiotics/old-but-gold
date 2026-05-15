import random
my_words_list = ["Animation", "Animator", "Stickpin", "Countdown", "Lucky", "Cat", "Translate", "Telephone", "Cards",
                 "Machine", "Indian", "Ocean", "Astronaut", "List", "Tuple", "String", "Mother", "Gamer", "Average"]

name = str(input("What is your name?: "))
print("Hello " + name + '!\n')

secret_word = random.choice(my_words_list)
lives = 10
guess_word = ""

while lives > 0:
    character_left = 0
    for character in secret_word:
        if character in guess_word:
            print(character)
        else:
            print('-')
            character_left += 1
    if character_left == 0:
        print("You Won!")
        break
    guess = str(input('\nEnter a letter: '))
    if len(guess) > 1:
        print("You must Enter a letter!")
        continue
    guess_word += guess
    if guess not in secret_word:
        lives -= 1
        print("\nWrong!")
        print(f"You have {lives} lives left")

        if lives == 0:
            print("You Lose!")
