import tkinter as tk
from tkinter import messagebox
def format_num(n):
    rounded = round(n, 2)
    return int(rounded) if rounded.is_integer() else rounded
def calculate(op):
    try:
        n1_raw = float(entry_num1.get())
        n2_raw = float(entry_num2.get())
        if op == "+": result_raw = n1_raw + n2_raw
        elif op == "-": result_raw = n1_raw - n2_raw
        elif op == "*": result_raw = n1_raw * n2_raw
        elif op == "/":
            if n2_raw == 0: raise ZeroDivisionError
            result_raw = n1_raw / n2_raw
        elif op == "^": result_raw = n1_raw ** n2_raw
        n1 = format_num(n1_raw)
        n2 = format_num(n2_raw)
        result = format_num(result_raw)
        
        label_result.config(text=f"{n1} {op} {n2} = {result}", fg="black")
        
    except ValueError:
        messagebox.showerror("Ошибка", "Введите числа.")
    except ZeroDivisionError:
        messagebox.showerror("Ошибка", "Нельзя поделить на ноль.")
    except OverflowError:
        messagebox.showerror("Ошибка", "Число слишком большое.")
root = tk.Tk()
root.title("Калькулятор Python")
root.geometry("300x320")

tk.Label(root, text="Число 1:").pack()
entry_num1 = tk.Entry(root)
entry_num1.pack()

tk.Label(root, text="Число 2:").pack()
entry_num2 = tk.Entry(root)
entry_num2.pack()

ops = [("Сумма", "+"), ("Разность", "-"), ("Умножение", "*"), ("Деление", "/"), ("Степень", "^")]
for (text, op) in ops:
    greg = tk.Frame(root)
    greg.pack(pady=5)
    tk.Button(greg, text=text, width=15, command=lambda o=op: calculate(o)).pack(side="left", padx=2)

label_result = tk.Label(root, text="Результат", font=("Times New Roman", 24, "bold"))
label_result.pack(pady=10)

root.mainloop()
