
import tkinter as tk

# Create the window
window = tk.Tk()
window.title("Nafi's Calculator")
window.geometry("340x480")
window.configure(bg="#202124")
window.resizable(False, False)

# Calculator variables
first_number = None
operator = None
new_number = True

display = tk.StringVar(value="0")


# Handle button clicks
def button_click(value):
    global first_number, operator, new_number

    current = display.get()

    # Clear everything
    if value == "AC":
        display.set("0")
        first_number = None
        operator = None
        new_number = True

    # Delete last digit
    elif value == "⌫":
        if len(current) > 1 and current != "Error":
            display.set(current[:-1])
        else:
            display.set("0")

    # Change positive/negative sign
    elif value == "+/-":
        if current != "Error":
            display.set(str(-float(current)))

    # Select an operator
    elif value in ["+", "-", "×", "÷"]:
        if current != "Error":
            first_number = float(current)
            operator = value
            new_number = True

    # Calculate the result
    elif value == "=":
        if first_number is None or operator is None:
            return

        try:
            second_number = float(current)

            if operator == "+":
                result = first_number + second_number

            elif operator == "-":
                result = first_number - second_number

            elif operator == "×":
                result = first_number * second_number

            elif operator == "÷":
                result = first_number / second_number

            display.set(f"{result:.12g}")

        except (ZeroDivisionError, ValueError):
            display.set("Error")

        first_number = None
        operator = None
        new_number = True

    # Enter decimal point
    elif value == ".":
        if new_number or current == "Error":
            display.set("0.")
            new_number = False

        elif "." not in current:
            display.set(current + ".")

    # Enter numbers
    else:
        if new_number or current in ["0", "Error"]:
            display.set(value)
            new_number = False
        else:
            display.set(current + value)


# Calculator title
title = tk.Label(
    window,
    text="CALCULATOR",
    font=("Helvetica", 12),
    bg="#202124",
    fg="#96969e"
)
title.pack(pady=(15, 5))


# Calculator display
display_label = tk.Label(
    window,
    textvariable=display,
    font=("Helvetica", 35),
    bg="#FF57FC",
    fg="white",
    anchor="e",
    padx=15,
    pady=15
)
display_label.pack(fill="x", padx=15, pady=10)


# Button container
button_frame = tk.Frame(window, bg="#FF7AE0")
button_frame.pack(fill="both", expand=True, padx=10)


# Button layout
buttons = [
    ["AC", "⌫", "+/-", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]


# Create buttons
for row_index, row in enumerate(buttons):

    column_index = 0

    for value in row:

        if value in ["+", "-", "×", "÷", "="]:
            background = "#e8c1ad"
            foreground = "#ff7ed4"

        elif value in ["AC", "⌫", "+/-"]:
            background = "#55565d"
            foreground = "white"

        else:
            background = "#34353b"
            foreground = "white"

        button = tk.Button(
            button_frame,
            text=value,
            font=("Helvetica", 20),
            bg=background,
            fg=foreground,
            activebackground="#bca093",
            activeforeground=foreground,
            relief="flat",
            borderwidth=0,
            highlightthickness=0,
            cursor="hand2",
            command=lambda v=value: button_click(v)
        )

        # Make the zero button twice as wide
        span = 2 if value == "0" else 1

        button.grid(
            row=row_index,
            column=column_index,
            columnspan=span,
            sticky="nsew",
            padx=4,
            pady=4
        )

        column_index += span


# Make buttons evenly sized
for column in range(4):
    button_frame.columnconfigure(column, weight=1)

for row in range(5):
    button_frame.rowconfigure(row, weight=1)


# Footer
footer = tk.Label(
    window,
    text="Made with Python ♡",
    font=("Helvetica", 10),
    bg="#FF89E5",
    fg="#00006C"
)
footer.pack(pady=12)


# Run the application
window.mainloop()
