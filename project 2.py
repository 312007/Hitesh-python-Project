# 
import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("400x500")

entry_var = tk.StringVar()

# Function to handle button press
def press(num):
    entry_var.set(entry_var.get() + str(num))

# Function to evaluate the expression
def equalpress():
    try:
        result = str(eval(entry_var.get()))
        entry_var.set(result)
    except:
        entry_var.set("Error")

# Function to clear entry
def clear():
    entry_var.set("")

# Entry box
entry = tk.Entry(root, textvariable=entry_var, font=("Arial", 20),
                 bd=10, relief="sunken", justify="right")
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=15, pady=10)

# Button layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

# Create buttons dynamically
for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, font=("Arial", 18), height=2, width=5,
                        command=equalpress, bg="lightgreen")
    else:
        btn = tk.Button(root, text=text, font=("Arial", 18), height=2, width=5,
                        command=lambda t=text: press(t))
    btn.grid(row=row, column=col, padx=5, pady=5)

# Clear button
# clear_btn = tk.Button(root, text="C", font=("Arial", 18), height=2, width=5,
#                       command=clear, bg="lightcoral")
# clear_btn.grid(row=5, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

root.mainloop()