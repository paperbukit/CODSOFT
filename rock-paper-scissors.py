# CODSOFT Task 4 - Rock Paper Scissors Game
# Author: Dhanush H S

import tkinter as tk
import random

# Game variables
user_score = 0
computer_score = 0

# Create window
window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("400x350")
window.configure(bg="white")

# Title
title = tk.Label(window, text="Rock Paper Scissors", font=("Arial", 18, "bold"))
title.pack(pady=20)

# Score
score_label = tk.Label(window, text="You: 0  |  Computer: 0", font=("Arial", 14))
score_label.pack(pady=10)

# Result
result_label = tk.Label(window, text="Choose Rock, Paper, or Scissors!", font=("Arial", 12))
result_label.pack(pady=20)

# Game function
def play(user_choice):
    global user_score, computer_score
    
    # Computer choice
    computer_choice = random.choice(["Rock", "Paper", "Scissors"])
    
    # Show choices
    choices_text = f"You: {user_choice}  |  Computer: {computer_choice}"
    
    # Determine winner
    if user_choice == computer_choice:
        result = "It's a tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You win!"
        user_score += 1
    else:
        result = "Computer wins!"
        computer_score += 1
    
    # Update display
    result_label.config(text=f"{choices_text}\n{result}")
    score_label.config(text=f"You: {user_score}  |  Computer: {computer_score}")

# Reset function
def reset():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    score_label.config(text="You: 0  |  Computer: 0")
    result_label.config(text="Choose Rock, Paper, or Scissors!")

# Buttons
button_frame = tk.Frame(window)
button_frame.pack(pady=30)

rock_btn = tk.Button(button_frame, text="Rock", font=("Arial", 12), width=10, command=lambda: play("Rock"))
rock_btn.pack(side=tk.LEFT, padx=5)

paper_btn = tk.Button(button_frame, text="Paper", font=("Arial", 12), width=10, command=lambda: play("Paper"))
paper_btn.pack(side=tk.LEFT, padx=5)

scissors_btn = tk.Button(button_frame, text="Scissors", font=("Arial", 12), width=10, command=lambda: play("Scissors"))
scissors_btn.pack(side=tk.LEFT, padx=5)

# Reset button
reset_btn = tk.Button(window, text="Reset Game", font=("Arial", 10), command=reset)
reset_btn.pack(pady=20)

# Run the game
window.mainloop()
