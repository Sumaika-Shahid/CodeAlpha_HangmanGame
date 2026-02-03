import random

words = ["queue", "rhythm", "pneumonia" , "psychology", "island", 
        "receipt", "subtle", "mnemonic", "colonel", "awkward",
        "xylophone", "dumbbell" ,"raspberry", "business",
        "schedule" ]
hangman_art={0: ("   ",
                 "   ",
                 "   "),
             1: (" o ",
                 "   ",
                 "   "),
             2: (" o ",
                 " | ",
                 "   "),
             3: (" o ",
                 "/| ",
                 "   "),
             4:(" o ",
                 "/|\\ ",
                 "   "), 
             5: (" o ",
                 "/|\\ ",
                 "/   "), 
             6: (" o ",
                 "/|\\ ",
                 "/ \\ ")}


def display_man(wrong_guesses):
    print("**********")
    for line in hangman_art[wrong_guesses]:
        print(line)
    print("**********")

def display_hint(hint):
    print(" ".join(hint))

def display_answer(answer):
    print(f"The answer was: {answer}")


def main():
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    total_lives = len(hangman_art)-1
    wrong_guesses = 0
    guessed_letters=set()
    is_running = True

    print("=" * 35)
    print("🎮  WELCOME TO THE HANGMAN GAME  🎮")
    print("=" * 35)
    print("Guess the hidden word, one letter at a time.")
    print(f"You have {total_lives} lives.")
    print("Good luck! \n")


    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        guess = input("Enter a letter: ").lower()

        if len(guess) !=1 or not guess.isalpha():
            print("Invalid Input!!")
            continue

        if guess in guessed_letters:
            print(f"{guess} is areadyy guessed.")
            continue

        guessed_letters.add(guess)
           

        if guess in answer:
            for i in range(len(answer)):
                if answer [i] == guess:
                    hint [i] = guess
        else:
            wrong_guesses+=1

        remaining_lives = total_lives - wrong_guesses
        print(f"You have {remaining_lives} lives left")

        if "_" not in hint:
            display_man(wrong_guesses)
            print("Yayyyyy You Win!")
            display_answer(answer)
            is_running=False

        elif wrong_guesses >= total_lives:
            display_man(wrong_guesses)
            print("Ooops You Lose!")
            display_answer(answer)
            is_running=False



if __name__ == "__main__":
    main()