import tkinter as tk
import math


def calculate(op):
    try:
        x = float(entry_x.get())
        y = float(entry_y.get())
    except ValueError:
        result_label.config(text="Error: Please enter valid numbers!", fg="#ff6b6b")
        return
    text = ""
    if op == "add":
        text = f"Result: {round(x + y, 4)}"
    elif op == "sub":
        text = f"Result: {round(x - y, 4)}"
    elif op == "mul":
        text = f"Result: {round(x * y, 4)}"
    elif op == "div":
        if y == 0:
            result_label.config(text="Error: Cannot divide by zero!", fg="#ff6b6b")
            return
        text = f"Result: {round(x / y, 4)}"
    elif op == "pow":
        try:
            text = f"Result: {round(math.pow(x, y), 4)}"
        except (OverflowError, ValueError):
            result_label.config(text="Error: Invalid power operation!", fg="#ff6b6b")
            return
    elif op == "sqrt":
        if x < 0 or y < 0:
            result_label.config(text="Error: No √ for negative numbers!", fg="#ff6b6b")
            return
        r1 = round(math.sqrt(x), 4)
        r2 = round(math.sqrt(y), 4)
        text = f"√X = {r1}   |   √Y = {r2}"

    result_label.config(text=text, fg="#4ecca3")


def clear():
    entry_x.delete(0, tk.END)
    entry_y.delete(0, tk.END)
    result_label.config(text="Result will appear here", fg="#a0a0b0")
    entry_x.focus()


# إعداد النافذة الرئيسية
root = tk.Tk()
root.title("Calculator Commander")
root.geometry("420x550")
root.resizable(False, False)
root.configure(bg="#1e1e2e")

# العنوان
title_label = tk.Label(
    root,
    text="Calculator Commander",
    font=("Segoe UI", 18, "bold"),
    bg="#1e1e2e",
    fg="#ffffff"
)
title_label.pack(pady=(22, 15))

# خانات إدخال X و Y
input_frame = tk.Frame(root, bg="#1e1e2e")
input_frame.pack(pady=5, padx=32, fill="x")

tk.Label(input_frame, text="X Value:", font=("Segoe UI", 11), bg="#1e1e2e", fg="#cdd6f4").pack(anchor="w")
entry_x = tk.Entry(
    input_frame,
    font=("Segoe UI", 13),
    bg="#2b2b3d",
    fg="#ffffff",
    insertbackground="#ffffff",
    bd=0,
    highlightthickness=1,
    highlightbackground="#45475a",
    highlightcolor="#89b4fa"
)
entry_x.pack(fill="x", ipady=7, pady=(4, 12))
entry_x.focus()

tk.Label(input_frame, text="Y Value:", font=("Segoe UI", 11), bg="#1e1e2e", fg="#cdd6f4").pack(anchor="w")
entry_y = tk.Entry(
    input_frame,
    font=("Segoe UI", 13),
    bg="#2b2b3d",
    fg="#ffffff",
    insertbackground="#ffffff",
    bd=0,
    highlightthickness=1,
    highlightbackground="#45475a",
    highlightcolor="#89b4fa"
)
entry_y.pack(fill="x", ipady=7, pady=(4, 10))

# زراير العمليات في شبكة (عمودين × 3 صفوف)
btn_frame = tk.Frame(root, bg="#1e1e2e")
btn_frame.pack(pady=15, padx=26, fill="x")
btn_frame.columnconfigure((0, 1), weight=1)

buttons = [
    ("Addition (+)", "add", 0, 0),
    ("Subtraction (-)", "sub", 0, 1),
    ("Multiplication (×)", "mul", 1, 0),
    ("Division (÷)", "div", 1, 1),
    ("Power (X^Y)", "pow", 2, 0),
    ("Square Root (√)", "sqrt", 2, 1),
]

for text, op, row, col in buttons:
    btn = tk.Button(
        btn_frame,
        text=text,
        font=("Segoe UI", 10, "bold"),
        bg="#313244",
        fg="#ffffff",
        activebackground="#89b4fa",
        activeforeground="#1e1e2e",
        bd=0,
        cursor="hand2",
        command=lambda o=op: calculate(o)
    )
    btn.grid(row=row, column=col, padx=6, pady=6, sticky="ew", ipady=9)

# زرار المسح
clear_btn = tk.Button(
    root,
    text="Clear",
    font=("Segoe UI", 10, "bold"),
    bg="#f38ba8",
    fg="#1e1e2e",
    activebackground="#eba0ac",
    bd=0,
    cursor="hand2",
    command=clear
)
clear_btn.pack(padx=32, fill="x", ipady=8)

# صندوق عرض النتيجة
result_frame = tk.Frame(root, bg="#161622", highlightbackground="#45475a", highlightthickness=1)
result_frame.pack(pady=22, padx=32, fill="x")

result_label = tk.Label(
    result_frame,
    text="Result will appear here",
    font=("Segoe UI", 13, "bold"),
    bg="#161622",
    fg="#a0a0b0",
    pady=15
)
result_label.pack()

root.mainloop()