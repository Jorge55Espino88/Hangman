from random import choice

# Constante global con los estados del ahorcado para 3 intentos
HANGMAN_PICS = [
    """
     +---+
         |
         |
         |
        ===""",  # 3 intentos restantes (Poste vacío)
    """
     +---+
     O   |
     |   |
         |
        ===""",  # 2 intentos restantes (Cabeza y cuerpo)
    """
     +---+
     O   |
    /|\\  |
         |
        ===""",  # 1 intento restante (Brazos)
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ==="""   # 0 intentos restantes (Game Over)
]

def run_game():
    secret_word:str = choice(["apple","secret","banana"])

    username = input("What is your name? >> ")
    print(f"Welcome to Hangman, {username}!")

    # Setup
    guessed_letters: str = ""
    remaining_attempts: int = 3

    while remaining_attempts > 0:
        current_stage= 3 - remaining_attempts
        print(HANGMAN_PICS[current_stage])

        blanks:int = 0

        print("Word: ", end="")
        for char in secret_word:
            if char in guessed_letters:
                print(char, end=" ")
            else:
                print("_", end=" ")
                blanks += 1
        print("\n")

        if blanks == 0:
            print("🎉 You got it! You won! 🎉")
            break

        guess:str = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter (A-Z).\n")
            continue

        if guess in guessed_letters:
            print(f"You already guessed this letter: {guess}, Please try again!\n")
            continue

        guessed_letters += guess

        if guess not in secret_word:
            remaining_attempts -= 1
            print(f"Sorry that was wrong...({remaining_attempts} attempt(s) remaining)\n")

            if remaining_attempts == 0:
                # Mostramos el último dibujo del ahorcado completo
                print(HANGMAN_PICS[3])
                print("No more attempts remaining. You lose! 😢")
                print(f"The word was: {secret_word}\n")
                break

if __name__ == '__main__':
    run_game()