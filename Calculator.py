# pip install pyinstaller
# pyinstaller --onefile TEST.py
import tkinter as tk
from tkinter import messagebox
import math
class Calculator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MESHO")
        self.root.geometry("320x500")
        self.root.resizable(False, False)
        
        # المتغيرات الأساسية
        self.expression = ""
        self.memory = 0
        
        # إنشاء الواجهة
        self.create_widgets()
        
    def create_widgets(self):
        # إطار العنوان (محاكاة شريط العنوان)
        title_bar = tk.Frame(self.root, bg='#e5e5e5', height=32, relief='raised', bd=1)
        title_bar.pack(fill='x', padx=2, pady=2)
        
        title_label = tk.Label(title_bar, text="Calculator", bg='#e5e5e5', font=('Segoe UI', 10))
        title_label.pack(side='left', padx=5)
        
        # شريط الأدوات
        toolbar = tk.Frame(self.root, bg='#f3f3f3', height=35, relief='groove', bd=1)
        toolbar.pack(fill='x', padx=2)
        
        mode_label = tk.Label(toolbar, text="Mesho George", bg="#f3f3f3", font=('Segoe UI', 15, 'bold'))
        mode_label.pack(pady=5)
        
        # شاشة العرض
        display_frame = tk.Frame(self.root, bg='#f3f3f3')
        display_frame.pack(fill='x', padx=10, pady=10)
        
        self.display_var = tk.StringVar(value="0")
        self.display = tk.Label(display_frame, textvariable=self.display_var, 
                               bg='#f3f3f3', fg='black', font=('Segoe UI', 24, 'bold'),
                               anchor='e', justify='right')
        self.display.pack(fill='x')
        
        # أزرار الذاكرة
        memory_frame = tk.Frame(self.root, bg='#f3f3f3')
        memory_frame.pack(fill='x', padx=10, pady=5)
        
       
        # أزرار الآلة الحاسبة الرئيسية
        buttons_frame = tk.Frame(self.root, bg='#f3f3f3')
        buttons_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # تعريف الأزرار
        buttons = [
            ['%', 'CE', 'C', '⌫'],
            ['⅟x', 'x²', '²√x', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '−'],
            ['1', '2', '3', '+'],
            ['+/-', '0', '.', '=']
        ]
        
        # إنشاء الأزرار
        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                if text == '=':
                    btn = tk.Button(buttons_frame, text=text, font=('Segoe UI', 12, 'bold'),
                                   bg="#05d4f8", fg='white', activebackground='#004578',
                                   command=self.calculate)
                else:
                    btn = tk.Button(buttons_frame, text=text, font=('Segoe UI', 11),
                                   bg="#ABF7E4", fg='black',
                                   command=lambda t=text: self.press(t))
                
                btn.grid(row=i, column=j, padx=2, pady=2, sticky='nsew')
                buttons_frame.rowconfigure(i, weight=1)
                buttons_frame.columnconfigure(j, weight=1)
    
    def press(self, key):
        if key == "C" or key == "CE":
            self.expression = ""
            self.display_var.set("0")
        elif key == "⌫":
            self.expression = self.expression[:-1]
            self.display_var.set(self.expression or "0")
        elif key == "+/-":
            if self.expression and self.expression[0] == '-':
                self.expression = self.expression[1:]
            else:
                self.expression = '-' + self.expression
            self.display_var.set(self.expression)
        elif key == "1/x":
            try:
                val = eval(self.expression)
                if val == 0:
                    self.display_var.set("Cannot divide by zero")
                    self.expression = ""
                else:
                    val = 1 / val
                    self.expression = str(val)
                    self.display_var.set(self.expression)
            except:
                self.display_var.set("error")
                self.expression = ""
        elif key == "x²":
            try:
                val = eval(self.expression)
                val = val * val
                self.expression = str(val)
                self.display_var.set(self.expression)
            except:
                self.display_var.set("Empty")
                self.expression = ""
        elif key == "²√x":
            try:
                val = eval(self.expression)
                if val < 0:
                    self.display_var.set("Invalid input")
                    self.expression = ""
                else:
                    val = math.sqrt(val)
                    self.expression = str(val)
                    self.display_var.set(self.expression)
            except:
                self.display_var.set("Empty")
                self.expression = ""
        elif key == "%":
            try:
                val = eval(self.expression)
                val = val / 100
                self.expression = str(val)
                self.display_var.set(self.expression)
            except:
                self.display_var.set("Empty")
                self.expression = ""
        else:
            # استبدال الرموز لتناسب eval في Python
            if key == '×':
                key = '×'
            elif key == '÷':
                key = '/'
            elif key == '−':
                key = '-'
            
            self.expression += key
            self.display_var.set(self.expression)
    
    def calculate(self):
        try:
            # استبدال الرموز قبل التقييم
            expression = self.expression.replace('×', '*').replace('÷', '/').replace('−', '-')
            result = eval(expression)
            self.expression = str(result)
            self.display_var.set(self.expression)
        except:
            self.display_var.set("error")
            self.expression = ""
    
    def memory_operation(self, operation):
        try:
            current_value = float(eval(self.expression))
            
            if operation == "M+":
                self.memory += current_value
            elif operation == "M−":
                self.memory -= current_value
            elif operation == "MS":
                self.memory = current_value
            elif operation == "MR":
                self.expression = str(self.memory)
                self.display_var.set(self.expression)
            elif operation == "MC":
                self.memory = 0
                
        except:
            messagebox.showerror("Error", "Invalid operation")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    calc = Calculator()
    calc.run()