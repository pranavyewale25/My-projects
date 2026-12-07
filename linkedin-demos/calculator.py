"""Four-operation desktop calculator."""
from decimal import Decimal, DecimalException
import operator

OPERATIONS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}

def calculate(left, operation, right):
    values = Decimal(left), Decimal(right)
    if not all(value.is_finite() for value in values):
        raise ValueError("Enter finite numbers")
    return OPERATIONS[operation](*values)

def main():
    import tkinter as tk
    from tkinter import ttk

    root = tk.Tk()
    root.title("Desktop Calculator")
    panel = ttk.Frame(root, padding=16)
    panel.pack()
    fields = []
    for row, label in enumerate(("First number", "Second number")):
        ttk.Label(panel, text=label).grid(row=row, column=0, sticky="w")
        field = ttk.Entry(panel)
        field.grid(row=row, column=1)
        fields.append(field)
    operation = tk.StringVar(value="+")
    result = tk.StringVar()
    ttk.Combobox(panel, textvariable=operation, values=list(OPERATIONS), state="readonly").grid(row=2, column=1)

    def refresh():
        try:
            result.set(str(calculate(fields[0].get(), operation.get(), fields[1].get())))
        except (DecimalException, ValueError):
            result.set("Enter valid numbers and avoid dividing by zero.")

    ttk.Button(panel, text="Calculate", command=refresh).grid(row=3, columnspan=2)
    ttk.Label(panel, textvariable=result).grid(row=4, columnspan=2)
    root.mainloop()

if __name__ == "__main__":
    main()
