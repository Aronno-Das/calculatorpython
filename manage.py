django.core.managementimport tkinter as tk
from tkinter import messagebox
import sympy as sp

class UltraCalc:
    def __init__(self, root):
        self.root = root
        self.root.title("Pro Scientific Calculator")
        self.root.geometry("450x650")
        self.root.configure(bg="#2c3e50")

        # Symbolic variable for calculus
        self.x = sp.Symbol('x')

        # Display
        self.display = tk.Entry(root, font=("Courier New", 22), bg="#ecf0f1", fg="#2c3e50", 
                               borderwidth=10, relief="flat", justify='right')
        self.display.pack(fill="x", padx=15, pady=20)

        # Button container
        self.btn_frame = tk.Frame(root, bg="#2c3e50")
        self.btn_frame.pack(expand=True, fill="both", padx=10, pady=10)

        # Button Layout: (Label, Type, Color)
        # Types: 'insert', 'calc' (immediate math), 'eval' (the equals sign)
        btns = [
            ('sin', 'insert', '#34495e'), ('cos', 'insert', '#34495e'), ('tan', 'insert', '#34495e'), ('log', 'insert', '#34495e'),
            ('diff', 'calc', '#e67e22'), ('integ', 'calc', '#e67e22'), ('Matrix', 'mat', '#e67e22'), ('C', 'clear', '#c0392b'),
            ('7', 'insert', '#ecf0f1'), ('8', 'insert', '#ecf0f1'), ('9', 'insert', '#ecf0f1'), ('/', 'insert', '#bdc3c7'),
            ('4', 'insert', '#ecf0f1'), ('5', 'insert', '#ecf0f1'), ('6', 'insert', '#ecf0f1'), ('*', 'insert', '#bdc3c7'),
            ('1', 'insert', '#ecf0f1'), ('2', 'insert', '#ecf0f1'), ('3', 'insert', '#ecf0f1'), ('-', 'insert', '#bdc3c7'),
            ('0', 'insert', '#ecf0f1'), ('.', 'insert', '#ecf0f1'), ('^', 'pow', '#bdc3c7'), ('+', 'insert', '#bdc3c7'),
            ('(', 'insert', '#95a5a6'), (')', 'insert', '#95a5a6'), ('x', 'insert', '#95a5a6'), ('=', 'solve', '#27ae60')
        ]

        for i, (text, kind, color) in enumerate(btns):
            fg_color = "white" if kind != 'insert' or text in ['7','8','9','4','5','6','1','2','3','0','.'] else "black"
            if text.isdigit() or text == '.': fg_color = "black"
            
            btn = tk.Button(self.btn_frame, text=text, font=("Arial", 12, "bold"),
                            bg=color, fg=fg_color, relief="raised",
                            command=lambda t=text, k=kind: self.on_press(t, k))
            btn.grid(row=i//4, column=i%4, sticky="nsew", padx=3, pady=3)

        for i in range(4): self.btn_frame.grid_columnconfigure(i, weight=1)
        for i in range(7): self.btn_frame.grid_rowconfigure(i, weight=1)

    def on_press(self, text, kind):
        curr = self.display.get()
        
        try:
            if kind == 'insert':
                self.display.insert(tk.END, text + ("(" if text in ['sin', 'cos', 'tan', 'log'] else ""))
            elif kind == 'pow':
                self.display.insert(tk.END, "**") # SymPy uses ** for power
            elif kind == 'clear':
                self.display.delete(0, tk.END)
            elif kind == 'calc':
                expr = sp.sympify(curr)
                res = sp.diff(expr, self.x) if text == 'diff' else sp.integrate(expr, self.x)
                self.set_result(res)
            elif kind == 'mat':
                m = sp.Matrix(eval(curr))
                self.set_result(f"Det: {m.det()}")
            elif kind == 'solve':
                # Handles equations and simplification
                res = sp.sympify(curr).evalf() if any(c in curr for c in 'sin cos tan log') else sp.sympify(curr)
                self.set_result(res)
        except Exception as e:
            messagebox.showerror("Math Error", "Check your syntax!\nExample: x**2 + sin(x)")

    def set_result(self, res):
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, str(res))

if __name__ == "__main__":
    root = tk.Tk()
    UltraCalc(root)
    root.mainloop()
    