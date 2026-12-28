import ast
import math
import operator
import tkinter as tk
from tkinter import messagebox


def safe_eval(expr: str) -> float:
    """Safely evaluate basic arithmetic expressions without raw eval()."""
    normalized = expr.replace('×', '*').replace('÷', '/').replace('−', '-')
    tree = ast.parse(normalized, mode='eval')

    binary_ops = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
    }
    unary_ops = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in binary_ops:
            return binary_ops[type(node.op)](_eval(node.left), _eval(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in unary_ops:
            return unary_ops[type(node.op)](_eval(node.operand))
        raise ValueError("Unsupported expression")

    return _eval(tree)


def format_result(value: float) -> str:
    if isinstance(value, float):
        if abs(value) >= 1e15 or (0 < abs(value) < 1e-6):
            return f"{value:g}"
        rounded = round(value, 10)
        if rounded == 0:
            return "0"
        if rounded.is_integer():
            return str(int(rounded))
        return f"{rounded:.10f}".rstrip('0').rstrip('.')
    return str(value)


class Calculator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Calculator")
        self.root.geometry("320x500")
        self.root.resizable(False, False)

        self.expression = ""
        self.memory = 0.0

        self.create_widgets()

    def create_widgets(self):
        title_bar = tk.Frame(self.root, bg='#e5e5e5', height=32, relief='raised', bd=1)
        title_bar.pack(fill='x', padx=2, pady=2)

        title_label = tk.Label(title_bar, text="Calculator", bg='#e5e5e5', font=('Segoe UI', 10))
        title_label.pack(side='left', padx=5)

        toolbar = tk.Frame(self.root, bg='#f3f3f3', height=35, relief='groove', bd=1)
        toolbar.pack(fill='x', padx=2)

        mode_label = tk.Label(toolbar, text="Standard", bg="#f3f3f3", font=('Segoe UI', 14, 'bold'))
        mode_label.pack(pady=5)

        display_frame = tk.Frame(self.root, bg='#f3f3f3')
        display_frame.pack(fill='x', padx=10, pady=10)

        self.display_var = tk.StringVar(value="0")
        self.display = tk.Label(
            display_frame,
            textvariable=self.display_var,
            bg='#f3f3f3',
            fg='black',
            font=('Segoe UI', 24, 'bold'),
            anchor='e',
            justify='right'
        )
        self.display.pack(fill='x')

        memory_frame = tk.Frame(self.root, bg='#f3f3f3')
        memory_frame.pack(fill='x', padx=10, pady=2)

        for col, mem_key in enumerate(['MC', 'MR', 'M+', 'M−', 'MS']):
            btn = tk.Button(
                memory_frame,
                text=mem_key,
                font=('Segoe UI', 9),
                bg='#f3f3f3',
                fg='black',
                relief='flat',
                activebackground='#e0e0e0',
                command=lambda op=mem_key: self.memory_operation(op)
            )
            btn.grid(row=0, column=col, padx=1, sticky='ew')
            memory_frame.columnconfigure(col, weight=1)

        buttons_frame = tk.Frame(self.root, bg='#f3f3f3')
        buttons_frame.pack(fill='both', expand=True, padx=10, pady=10)

        buttons = [
            ['%', 'CE', 'C', '⌫'],
            ['⅟x', 'x²', '²√x', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '−'],
            ['1', '2', '3', '+'],
            ['+/-', '0', '.', '=']
        ]

        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                if text == '=':
                    btn = tk.Button(
                        buttons_frame,
                        text=text,
                        font=('Segoe UI', 12, 'bold'),
                        bg="#05d4f8",
                        fg='white',
                        activebackground='#004578',
                        command=self.calculate
                    )
                else:
                    btn = tk.Button(
                        buttons_frame,
                        text=text,
                        font=('Segoe UI', 11),
                        bg="#ABF7E4",
                        fg='black',
                        command=lambda t=text: self.press(t)
                    )

                btn.grid(row=i, column=j, padx=2, pady=2, sticky='nsew')
                buttons_frame.rowconfigure(i, weight=1)
                buttons_frame.columnconfigure(j, weight=1)

    def _set_value(self, value: float):
        result = format_result(value)
        self.expression = result
        self.display_var.set(result)

    def press(self, key):
        if key in ("C", "CE"):
            self.expression = ""
            self.display_var.set("0")
        elif key == "⌫":
            self.expression = self.expression[:-1]
            self.display_var.set(self.expression or "0")
        elif key == "+/-":
            if not self.expression or self.expression == "0":
                return
            if self.expression.startswith('-'):
                self.expression = self.expression[1:]
            else:
                self.expression = '-' + self.expression
            self.display_var.set(self.expression)
        elif key == "⅟x":
            try:
                val = safe_eval(self.expression)
                if val == 0:
                    self.display_var.set("Cannot divide by zero")
                    self.expression = ""
                else:
                    self._set_value(1 / val)
            except (ZeroDivisionError, ValueError, SyntaxError, TypeError):
                self.display_var.set("Error")
                self.expression = ""
        elif key == "x²":
            try:
                val = safe_eval(self.expression)
                self._set_value(val * val)
            except (ValueError, SyntaxError, TypeError):
                self.display_var.set("Empty")
                self.expression = ""
        elif key == "²√x":
            try:
                val = safe_eval(self.expression)
                if val < 0:
                    self.display_var.set("Invalid input")
                    self.expression = ""
                else:
                    self._set_value(math.sqrt(val))
            except (ValueError, SyntaxError, TypeError):
                self.display_var.set("Empty")
                self.expression = ""
        elif key == "%":
            try:
                val = safe_eval(self.expression)
                self._set_value(val / 100)
            except (ValueError, SyntaxError, TypeError):
                self.display_var.set("Empty")
                self.expression = ""
        else:
            if self.expression == "0" and key.isdigit():
                self.expression = key
            else:
                self.expression += key
            self.display_var.set(self.expression)

    def calculate(self):
        if not self.expression:
            return
        try:
            result = safe_eval(self.expression)
            self._set_value(result)
        except ZeroDivisionError:
            self.display_var.set("Cannot divide by zero")
            self.expression = ""
        except (ValueError, SyntaxError, TypeError):
            self.display_var.set("Error")
            self.expression = ""

    def memory_operation(self, operation):
        try:
            if operation == "MR":
                self._set_value(self.memory)
                return
            if operation == "MC":
                self.memory = 0.0
                return

            if not self.expression:
                return
            current_value = float(safe_eval(self.expression))

            if operation == "M+":
                self.memory += current_value
            elif operation == "M−":
                self.memory -= current_value
            elif operation == "MS":
                self.memory = current_value
        except (ZeroDivisionError, ValueError, SyntaxError, TypeError):
            messagebox.showerror("Error", "Invalid operation")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    calc = Calculator()
    calc.run()
