# CODSOFT Task 2 - Simple Calculator with GUI
# Author: Dhanush H S

import tkinter as tk

# Variables
current = "0"
operator = ""
previous = 0

# Create window
window = tk.Tk()
window.title("Simple Calculator")
window.geometry("300x400")

# Display
display = tk.Entry(window, width=30, font=("Arial", 14), justify="right")
display.pack(pady=10)
display.insert(0, "0")

# Functions
def click_number(num):
    global current
    if current == "0":
        current = str(num)
    else:
        current = current + str(num)
    display.delete(0, tk.END)
    display.insert(0, current)

def click_operator(op):
    global current, operator, previous
    previous = float(current)
    operator = op
    current = "0"

def click_equals():
    global current, operator, previous
    try:
        if operator == "+":
            result = previous + float(current)
        elif operator == "-":
            result = previous - float(current)
        elif operator == "*":
            result = previous * float(current)
        elif operator == "/":
            if float(current) == 0:
                display.delete(0, tk.END)
                display.insert(0, "Error")
                return
            result = previous / float(current)
        
        # Show result
        current = str(int(result)) if result == int(result) else str(result)
        display.delete(0, tk.END)
        display.insert(0, current)
        operator = ""
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

def click_clear():
    global current, operator, previous
    current = "0"
    operator = ""
    previous = 0
    display.delete(0, tk.END)
    display.insert(0, "0")

# Create buttons
button_frame = tk.Frame(window)
button_frame.pack()

# Button style
btn_style = {"width": 5, "height": 2, "font": ("Arial", 12)}

# Row 1
tk.Button(button_frame, text="C", command=click_clear, **btn_style).grid(row=0, column=0, padx=2, pady=2)
tk.Button(button_frame, text="/", command=lambda: click_operator("/"), **btn_style).grid(row=0, column=3, padx=2, pady=2)

# Row 2
tk.Button(button_frame, text="7", command=lambda: click_number(7), **btn_style).grid(row=1, column=0, padx=2, pady=2)
tk.Button(button_frame, text="8", command=lambda: click_number(8), **btn_style).grid(row=1, column=1, padx=2, pady=2)
tk.Button(button_frame, text="9", command=lambda: click_number(9), **btn_style).grid(row=1, column=2, padx=2, pady=2)
tk.Button(button_frame, text="*", command=lambda: click_operator("*"), **btn_style).grid(row=1, column=3, padx=2, pady=2)

# Row 3
tk.Button(button_frame, text="4", command=lambda: click_number(4), **btn_style).grid(row=2, column=0, padx=2, pady=2)
tk.Button(button_frame, text="5", command=lambda: click_number(5), **btn_style).grid(row=2, column=1, padx=2, pady=2)
tk.Button(button_frame, text="6", command=lambda: click_number(6), **btn_style).grid(row=2, column=2, padx=2, pady=2)
tk.Button(button_frame, text="-", command=lambda: click_operator("-"), **btn_style).grid(row=2, column=3, padx=2, pady=2)

# Row 4
tk.Button(button_frame, text="1", command=lambda: click_number(1), **btn_style).grid(row=3, column=0, padx=2, pady=2)
tk.Button(button_frame, text="2", command=lambda: click_number(2), **btn_style).grid(row=3, column=1, padx=2, pady=2)
tk.Button(button_frame, text="3", command=lambda: click_number(3), **btn_style).grid(row=3, column=2, padx=2, pady=2)
tk.Button(button_frame, text="+", command=lambda: click_operator("+"), **btn_style).grid(row=3, column=3, padx=2, pady=2)

# Row 5
tk.Button(button_frame, text="0", command=lambda: click_number(0), **btn_style).grid(row=4, column=0, columnspan=2, padx=2, pady=2, sticky="ew")
tk.Button(button_frame, text="=", command=click_equals, **btn_style).grid(row=4, column=2, columnspan=2, padx=2, pady=2, sticky="ew")

# Run the calculator
window.mainloop()
