# CODSOFT Task 3 - Password Generator
# Author: Dhanush H S

import tkinter as tk
import random
import string

# Create window
window = tk.Tk()
window.title("Password Generator")
window.geometry("400x300")
window.configure(bg="#f0f0f0")

# Title
title = tk.Label(window, text="Password Generator", font=("Arial", 18, "bold"), bg="#f0f0f0")
title.pack(pady=20)

# Length input
length_frame = tk.Frame(window, bg="#f0f0f0")
length_frame.pack(pady=10)

tk.Label(length_frame, text="Password Length:", font=("Arial", 12), bg="#f0f0f0").pack(side=tk.LEFT)
length_entry = tk.Entry(length_frame, font=("Arial", 12), width=5)
length_entry.pack(side=tk.LEFT, padx=10)
length_entry.insert(0, "12")  # Default length

# Password display
password_frame = tk.Frame(window, bg="#f0f0f0")
password_frame.pack(pady=20)

tk.Label(password_frame, text="Generated Password:", font=("Arial", 12), bg="#f0f0f0").pack()
password_display = tk.Entry(password_frame, font=("Arial", 14), width=30, justify="center")
password_display.pack(pady=5)

# Functions
def generate_password():
    try:
        length = int(length_entry.get())
        if length < 1:
            password_display.delete(0, tk.END)
            password_display.insert(0, "Length must be at least 1")
            return
        
        # Characters to use in password
        characters = string.ascii_letters + string.digits + "!@#$%^&*"
        
        # Generate random password
        password = ""
        for i in range(length):
            password += random.choice(characters)
        
        # Display password
        password_display.delete(0, tk.END)
        password_display.insert(0, password)
        
    except:
        password_display.delete(0, tk.END)
        password_display.insert(0, "Please enter a valid number")

def copy_password():
    password = password_display.get()
    if password and password not in ["Please enter a valid number", "Length must be at least 1"]:
        window.clipboard_clear()
        window.clipboard_append(password)
        status_label.config(text="Password copied to clipboard!")
    else:
        status_label.config(text="No password to copy")

# Buttons
button_frame = tk.Frame(window, bg="#f0f0f0")
button_frame.pack(pady=20)

generate_btn = tk.Button(
    button_frame, 
    text="Generate Password", 
    font=("Arial", 12), 
    bg="#4CAF50", 
    fg="white", 
    width=15,
    command=generate_password
)
generate_btn.pack(side=tk.LEFT, padx=5)

copy_btn = tk.Button(
    button_frame, 
    text="Copy Password", 
    font=("Arial", 12), 
    bg="#2196F3", 
    fg="white", 
    width=15,
    command=copy_password
)
copy_btn.pack(side=tk.LEFT, padx=5)

# Status label
status_label = tk.Label(window, text="Enter length and click Generate", font=("Arial", 10), bg="#f0f0f0", fg="gray")
status_label.pack(pady=10)

# Run the application
window.mainloop()
