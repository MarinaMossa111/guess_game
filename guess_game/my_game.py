import tkinter as tk
from tkinter import messagebox
import random

root = tk.Tk()
root.title("Guess the Number")
root.geometry("300x300")

# Generate random number
secret_number = random.randint(1, 100)
attempts = 0
max_attempts = 5

# Create widgets
label = tk.Label(root, text="Guess a number between 1-100", font=("Arial", 12))
label.pack(pady=10)

attempts_label = tk.Label(root, text=f"Attempts left: {max_attempts}")
attempts_label.pack()

entry = tk.Entry(root, font=("Arial", 14), width=10)
entry.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 10))
result_label.pack(pady=5)


def check_guess():
    global attempts

    try:
        guess = int(entry.get())
    except:
        messagebox.showerror("Error", "Please enter a number!")
        return

    attempts += 1
    attempts_left = max_attempts - attempts
    attempts_label.config(text=f"Attempts left: {attempts_left}")

    if guess == secret_number:
        result_label.config(text=f" You won! Number was {secret_number}")
        messagebox.showinfo("Winner!", f"You guessed it in {attempts} attempts!")
    elif guess > secret_number:
        result_label.config(text="Too high! Try a smaller number")
    else:
        result_label.config(text="Too low! Try a bigger number")

    entry.delete(0, tk.END)

    if attempts >= max_attempts and guess != secret_number:
        result_label.config(text=f"Game over! Number was {secret_number}")
        messagebox.showinfo("Game Over", f"The number was {secret_number}")


def restart_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    attempts_label.config(text=f"Attempts left: {max_attempts}")
    result_label.config(text="Game restarted! Guess again")
    entry.delete(0, tk.END)


# Buttons
guess_btn = tk.Button(root, text="Guess", command=check_guess, bg="lightgreen")
guess_btn.pack(pady=5)

restart_btn = tk.Button(root, text="Restart", command=restart_game, bg="lightcoral")
restart_btn.pack(pady=5)

# Press Enter to guess
entry.bind("<Return>", lambda event: check_guess())

root.mainloop()
