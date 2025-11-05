# PythonBeginnings
## Project Overview
> Welcome to PythonBeginnings, a collection of beginner-friendly Python projects created as part of my journey into software engineering, embedded systems, and artificial intelligence.

> This repository contains simple yet powerful tools that demonstrate core programming concepts like input handling, conditionals, loops, functions, and error checking.

---

## Table of Contents
- [Project Overview](#project-overview)
- [Project Structure](#project-structure)
- [Features](#features)
- [Getting Started](#getting-started)
- [About the Author](#about-the-author)
- [License](#license)

---
## Project Structure

| File Name             | Description                                                            |
|-----------------------|------------------------------------------------------------------------|
| hello.py              | A friendly greeting script to kick things off                          |
| simple_calculator.py  | A basic calculator with input validation and multiple operations       |
| guess_number_game.py  | A number guessing game with difficulty levels, lives, and replay logic |
| README.md             | This file which includes project overview and documentation            |

---

## Features
simple_calculator.py

A command-line calculator that supports:

- ➕ Addition
- ➖ Subtraction
- ✖️ Multiplication
- ➗ Division (with zero-check)
- 🔁 Input validation for non-numeric entries
- 🛑 Quit anytime by typing q
- 🔄 Loops until the user chooses to exit

Sample Interaction:
`
Choose operation:
1. Add
2. Subtract
3. Multiply
4. Divide
Q. Quit
Enter choice (1/2/3/4/Q): 2
Enter first number (or Q to quit): 10
Enter second number (or Q to quit): 3
Result: 7.0
`

---

🎯 guess_number_game.py

A fun number guessing game with:

- 🎮 Difficulty levels:
  - Easy: 1–10
  - Intermediate: 1–100
  - Hard: 1–1000
- ❤️ 6 lives per round
- 🔼🔽 Hints if the guess is too high or too low
- ❌ Input validation for letters, symbols, and out-of-range guesses
- 🔁 Replay option after each game
- 🛑 Quit anytime by typing q

Sample Interaction:
`
Choose difficulty:
1. Easy (1–10)
2. Intermediate (1–100)
3. Hard (1–1000)
Q. Quit
Enter choice: 2

I'm thinking of a number between 1 and 100. You have 6 lives.
Enter your guess (or Q to quit): 50
🔼 Too low.
Lives remaining: 5
`

---

👋 hello.py

A simple script that prints a welcome message to the user. Great for testing your Python setup.

---

## Getting Started

To run any of the scripts:

1. Clone the repository:
   `bash
   git clone https://github.com/kaludevhub/PythonBeginnings.git
   cd PythonBeginnings
   `

2. Run a script:
   `bash
   python simple_calculator.py
   `

## About the Author

Hi, Onyedikachi Kalu here, an engineer with a passion for electronics, embedded systems, software development, and artificial intelligence.

Follow my journey on [GitHub](https://github.com/kaludevhub) as I code, engineer, and innovate, one project at a time.

## License

This project is open-source and available under the MIT License.