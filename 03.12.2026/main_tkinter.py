
import tkinter as tk
from tkinter import messagebox

# Цвета
BG = "#F3F5FA"
CARD = "#FFFFFF"
BLUE = "#7189DB"
TEXT = "#29364A"
MUTED = "#8491A5"

def calculate():
    try:
        weight = float(entry_weight.get())
        height = float(entry_height.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror("Ошибка", "Введите положительные значения!")
            return

        height = height / 100
        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Недостаточная масса тела"
        elif bmi < 25:
            category = "Нормальная масса тела"
        elif bmi < 30:
            category = "Избыточная масса тела"
        else:
            category = "Ожирение"

        result.config(
            text=f"{bmi:.2f}\n{category}",
            fg=BLUE
        )

    except ValueError:
        messagebox.showerror("Ошибка", "Введите числа!")

def clear():
    entry_weight.delete(0, tk.END)
    entry_height.delete(0, tk.END)
    result.config(text="Здесь появится результат", fg=MUTED)

# Окно
window = tk.Tk()
window.title("BMI Calculator")
window.geometry("620x740")
window.configure(bg=BG)
window.resizable(False, False)

# Заголовок
tk.Label(
    window,
    text="BMI Calculator",
    font=("Arial", 23, "bold"),
    bg=BG,
    fg=TEXT
).pack(pady=(30, 5))

tk.Label(
    window,
    text="Узнай свой индекс массы тела",
    font=("Arial", 10),
    bg=BG,
    fg=MUTED
).pack(pady=(0, 25))

# Карточка ввода
card = tk.Frame(window, bg=CARD, padx=25, pady=25)
card.pack(padx=25, fill="x")

tk.Label(
    card, text="Вес (кг)",
    font=("Arial", 11, "bold"),
    bg=CARD, fg=TEXT
).pack(anchor="w")

entry_weight = tk.Entry(
    card, font=("Arial", 13),
    bg=BG, fg=TEXT, relief="flat"
)
entry_weight.pack(fill="x", ipady=10, pady=(7, 20))

tk.Label(
    card, text="Рост (см)",
    font=("Arial", 11, "bold"),
    bg=CARD, fg=TEXT
).pack(anchor="w")

entry_height = tk.Entry(
    card, font=("Arial", 13),
    bg=BG, fg=TEXT, relief="flat"
)
entry_height.pack(fill="x", ipady=10, pady=(7, 20))

# Кнопка расчёта
tk.Button(
    card,
    text="Рассчитать ИМТ",
    command=calculate,
    font=("Arial", 11, "bold"),
    bg=BLUE,
    fg="white",
    activebackground="#5D75C5",
    activeforeground="white",
    relief="flat",
    cursor="hand2"
).pack(fill="x", ipady=10)

# Кнопка очистки
tk.Button(
    card,
    text="Очистить",
    command=clear,
    font=("Arial", 10),
    bg=CARD,
    fg=MUTED,
    relief="flat",
    cursor="hand2"
).pack(pady=(10, 0))

# Карточка результата
result_card = tk.Frame(window, bg=CARD, padx=20, pady=20)
result_card.pack(padx=25, pady=20, fill="x")

tk.Label(
    result_card,
    text="ТВОЙ РЕЗУЛЬТАТ",
    font=("Arial", 9, "bold"),
    bg=CARD,
    fg=MUTED
).pack()

result = tk.Label(
    result_card,
    text="Здесь появится результат",
    font=("Arial", 15, "bold"),
    bg=CARD,
    fg=MUTED,
    justify="center"
)
result.pack(pady=12)

tk.Label(
    window,
    text="BMI Calculator • Python + Tkinter",
    font=("Arial", 9),
    bg=BG,
    fg=MUTED
).pack(pady=5)

window.mainloop()
