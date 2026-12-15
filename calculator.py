import tkinter as tk
from tkinter import messagebox


# ---------------------------------
# 1. MAIN WINDOW
# ---------------------------------

root = tk.Tk()

root.title("Smart Calculator")
root.geometry("380x570")
root.resizable(False, False)
root.configure(bg="#202938")


# ---------------------------------
# 2. VARIABLES
# ---------------------------------

expression = ""
history = []


# ---------------------------------
# 3. DISPLAY
# ---------------------------------

display = tk.StringVar()

entry = tk.Entry(
    root,
    textvariable=display,
    font=("Arial", 25),
    bg="#EAF2F8",
    fg="#17202A",
    justify="right",
    bd=8
)

entry.pack(
    fill="x",
    padx=15,
    pady=20,
    ipady=12
)


# ---------------------------------
# 4. BUTTON FUNCTIONS
# ---------------------------------

def press(value):

    global expression

    expression += str(value)

    display.set(expression)


def clear():

    global expression

    expression = ""

    display.set("")


def delete():

    global expression

    expression = expression[:-1]

    display.set(expression)


def percentage():

    global expression

    try:

        if expression == "":
            return

        result = safe_calculate(expression)

        result = result / 100

        expression = str(result)

        display.set(expression)

    except Exception:

        display.set("Error")

        expression = ""


def change_sign():

    global expression

    try:

        if expression == "":
            return

        result = safe_calculate(expression)

        result = -result

        expression = str(result)

        display.set(expression)

    except Exception:

        display.set("Error")

        expression = ""


# ---------------------------------
# 5. SAFE CALCULATION
# ---------------------------------

import ast
import operator


operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def safe_calculate(expression):

    def evaluate(node):

        if isinstance(node, ast.Expression):

            return evaluate(node.body)

        elif isinstance(node, ast.Constant):

            if type(node.value) in (int, float):
                return node.value

            raise ValueError("Invalid number")

        elif isinstance(node, ast.BinOp):

            left = evaluate(node.left)

            right = evaluate(node.right)

            op = operators.get(type(node.op))

            if op is None:
                raise ValueError("Invalid operator")

            return op(left, right)

        elif isinstance(node, ast.UnaryOp):

            value = evaluate(node.operand)

            op = operators.get(type(node.op))

            if op is None:
                raise ValueError("Invalid operator")

            return op(value)

        else:

            raise ValueError("Invalid expression")

    tree = ast.parse(expression, mode="eval")

    return evaluate(tree)


# ---------------------------------
# 6. CALCULATE BUTTON
# ---------------------------------

def calculate():

    global expression

    try:

        if expression == "":
            return

        result = safe_calculate(expression)

        history.append(
            expression + " = " + str(result)
        )

        expression = str(result)

        display.set(expression)

    except ZeroDivisionError:

        display.set("Cannot divide by zero")

        expression = ""

    except Exception:

        display.set("Invalid Expression")

        expression = ""


# ---------------------------------
# 7. BUTTON DESIGN
# ---------------------------------

buttons = [

    ["C", "⌫", "%", "÷"],

    ["7", "8", "9", "×"],

    ["4", "5", "6", "−"],

    ["1", "2", "3", "+"],

    ["+/-", "0", ".", "="]

]


# ---------------------------------
# 8. CREATE BUTTONS
# ---------------------------------

for row in buttons:

    frame = tk.Frame(
        root,
        bg="#202938"
    )

    frame.pack(
        expand=True,
        fill="both",
        padx=8
    )

    for item in row:

        if item == "C":

            command = clear

        elif item == "⌫":

            command = delete

        elif item == "%":

            command = percentage

        elif item == "+/-":

            command = change_sign

        elif item == "=":

            command = calculate

        else:

            symbols = {
                "×": "*",
                "÷": "/",
                "−": "-"
            }

            value = symbols.get(item, item)

            command = lambda x=value: press(x)

        color = "#34495E"

        if item in ["+", "−", "×", "÷", "="]:
            color = "#2874A6"

        if item == "C":
            color = "#C0392B"

        button = tk.Button(

            frame,

            text=item,

            font=("Arial", 17, "bold"),

            bg=color,

            fg="white",

            activebackground="#5DADE2",

            activeforeground="white",

            relief="flat",

            command=command

        )

        button.pack(

            side="left",

            expand=True,

            fill="both",

            padx=4,

            pady=4

        )


# ---------------------------------
# 9. KEYBOARD SUPPORT
# ---------------------------------

def keyboard_input(event):

    key = event.char

    if key in "0123456789.+-*/":

        press(key)

    elif event.keysym == "Return":

        calculate()

    elif event.keysym == "BackSpace":

        delete()

    elif event.keysym == "Escape":

        clear()


root.bind("<Key>", keyboard_input)


# ---------------------------------
# 10. MAIN LOOP
# ---------------------------------

root.mainloop()