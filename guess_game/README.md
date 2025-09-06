Number Guessing Game 🎯

Overview

A graphical number guessing game built with Python's Tkinter library. The player has 5 attempts to guess a randomly generated number between 1 and 100. The game provides real-time feedback and maintains a history of all guesses.

Features

· 🎨 Graphical User Interface - Clean and modern UI with colors and visual feedback
· 📊 Attempts Counter - Shows remaining attempts in real-time
· 📝 Guess History - Maintains a history of all previous guesses with feedback
· ⚡ Keyboard Support - Press Enter to submit guesses quickly
· 🔄 Restart Functionality - Play multiple rounds without exiting
· ✅ Input Validation - Ensures only valid numbers between 1-100 are accepted
· 🎮 Visual Feedback - Emoji indicators for high/low guesses and wins
· 📱 Responsive Design - Works on different screen sizes

How to Run

Prerequisites

· Python 3.x installed on your system
· No additional packages required (uses built-in Tkinter)

Installation & Execution

1. Save the GUI game file as my_game.py
2. Save the console game file as guess_game.py
3. Open terminal/command prompt in the file's directory
4. Run the graphical version:

bash
python my_game.py


1. Or run the console version:

bash
python guess_game.py


Game Files

my_game.py - Graphical Version

· Full GUI interface with buttons and visual elements
· Real-time updates of attempts and results
· Guess history panel showing all previous attempts
· Color-coded feedback and emoji indicators

guess_game.py - Console Version

· Simple text-based interface
· Basic gameplay without graphical elements
· Same game logic as graphical version
· Lightweight and fast to run

Game Instructions

For Graphical Version (my_game.py):

1. Enter your guess (1-100) in the text box
2. Press Enter or click the "Guess" button
3. Receive immediate feedback with emojis
4. Watch your attempts counter decrease
5. Check the history panel for all previous guesses
6. Use the "Restart" button to play again

For Console Version (guess_game.py):

1. Follow the text instructions in the console
2. Enter your guess when prompted
3. Read the text feedback after each guess
4. Type 'y' or 'n' when asked to play again

Technical Details

Built With:

· Python 3.x
· Tkinter (for GUI version)
· Random module (for number generation)

Color Scheme (GUI Version):

· Background: Dark blue (#2c3e50)
· Buttons: Green (#27ae60) and Red (#e74c3c)
· Text: White and light colors for contrast
· History box: Dark gray (#34495e)

Game Rules

· Secret number is randomly generated between 1-100
· Maximum of 5 attempts per round
· Invalid inputs are rejected with error messages
· Game ends when you guess correctly or run out of attempts
· Both versions offer replay functionality

Which Version to Choose?

· Choose my_game.py for a visual, interactive experience
· Choose guess_game.py for a quick, lightweight text-based game

Troubleshooting

If you encounter issues:

1. Ensure Python is properly installed
2. Verify the file runs with: python --version
3. Make sure you're in the correct directory when running the game
4. For GUI issues, ensure your system supports Tkinter

---

Enjoy the game! 🎮 Choose your preferred version and start guessing!

---
*Internship:* Codveda Technology  
*Domain:* Python Development  
*Task:* Level 2 - Task3 - Guess Game 

---