# 🪨📄✂️ Rock–Paper–Scissors (Python)#

A simple Python console game where you face off against the computer in the classic Rock–Paper–Scissors match!
This beginner-friendly project demonstrates the use of conditionals, functions, random number generation, and user input.

🎯 Overview

The game randomly selects Rock, Paper, or Scissors for the computer.
You type your own choice as a number (0, 1, or 2), and the program displays the ASCII art for both players before declaring the winner.

🧩 Features

✅ Play directly in your terminal or PyCharm console
✅ Random computer choice using Python’s random module
✅ ASCII art for rock, paper, and scissors
✅ Win/Lose/Draw outcomes
✅ Input validation for invalid choices

🖼️ Game Art

Rock

    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)


Paper

     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)


Scissors

    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)

🧠 How It Works

The program imports the random module.

You enter a number corresponding to your choice:

0 → Rock

1 → Paper

2 → Scissors

The computer generates a random number between 0 and 2.

The function result_show() prints both choices using ASCII art.

Conditional statements determine the outcome:

Rock beats Scissors

Scissors beats Paper

Paper beats Rock

Same choice = Draw

🚀 Run the Game
🔧 Requirements

Python 3.x

Any text editor or IDE (PyCharm, VS Code, etc.)

▶️ Steps

Save the script as RockPaperScissors.py.

Open your terminal (or run inside PyCharm).

Run the program:

python3 RockPaperScissors.py


Enter your choice when prompted:

What do you choose: rock, paper, or scissors? Type "0" for rock, "1" for paper or "2" for scissors:


View the results and winner message.

💡 Example Gameplay
What do you choose: rock, paper, or scissors? Type "0" for rock, "1" for paper or "2" for scissors: 1

     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)

Computer chose:
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)

You Win! 🎉

