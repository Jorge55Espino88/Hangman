# Hangman Game (CLI Version) 🪓

A robust and interactive Command Line Interface (CLI) implementation of the classic Hangman game built with Python. This project highlights dynamic state rendering using ASCII art, strict input control, and clean modular structures designed for a professional portfolio.

## 🚀 Key Features

* **Dynamic ASCII Art Rendering:** Features a state-driven layout that updates a visual gallows illustration in real time based on the player's remaining life cycles.
* **Granular Text Validation:** Implements multi-layered string sanitization with `.strip().lower()` and `.isalpha()`, making the engine completely bulletproof against numeric values, symbols, empty spaces, or accidental multi-character entries.
* **History Tracking:** Prevents redundant life penalties by accurately cataloging and cross-referencing previously guessed characters (`guessed_letters`).
* **Semantic & Cohesive Codebase:** Utilizes explicit data typing (`variable: str`) and context-specific variables tailored to look clean, expressive, and maintainable.

## 🛠️ Technical Stack

* **Language:** Python 3.x
* **Core Libraries:** `random` (Standard Library)
* **Key Patterns:** Constant Management, State-by-Index Mapping, Data-Type Sanitization.

## 📦 Installation & Execution

1. Clone this repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/hangman-cli.git](https://github.com/YOUR_USERNAME/hangman-cli.git)
2. Navigate to the folder:
    ```bash
    cd hangman-cli
3. Run the application:
    ```bash
    python main.py
   
🎮 Game Rules & Mechanics
1. The game initializes by greeting the player and randomly picking a secret word (apple, secret, banana).

2. The user has 3 attempts to crack the code.

3. Every incorrect guess advances the execution index of the HANGMAN_PICS array, drawing a new piece of the character.

4. Inputting invalid data (like empty spaces or integers) returns an informative alert without draining attempts.

5. The game concludes immediately upon either uncovering all hidden characters (Win) or running out of chances (Loss).