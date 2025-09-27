import tkinter as tk

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.current_input = ""
        self.create_widgets()

    def create_widgets(self):
        self.display = tk.Entry(self.root, font=("Arial", 20), bd=5, relief=tk.GROOVE, justify=tk.RIGHT)
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        button_texts = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
            ('C', 5, 0), ('<-', 5, 1)
        ]

        for btn_text, row, col in button_texts:
            self.create_button(btn_text, row, col)

    def create_button(self, text, row, col):
        button = tk.Button(self.root, text=text, font=("Arial", 16), relief=tk.GROOVE, bd=3,
                           command=lambda: self.on_button_click(text))
        button.grid(row=row, column=col, padx=5, pady=5, sticky='nsew')

    def on_button_click(self, button_text):
        if button_text == "=":
            try:
                result = eval(self.current_input)
                self.current_input = str(result)
            except Exception as e:
                self.current_input = "Error"
        elif button_text == "C":
            self.current_input = ""
        elif button_text == "<-":
            self.current_input = self.current_input[:-1]
        else:
            self.current_input += button_text

        self.update_display()

    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, self.current_input)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
