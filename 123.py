import tkinter as tk
from tkinter import messagebox

# --- Данные для учета ---
finance_data = {
    "Доходы": [],
    "Расходы": []
}

# --- Функции для работы приложения ---
def add_income():
    try:
        amount = float(entry_amount.get())
        description = entry_desc.get()
        finance_data["Доходы"].append((description, amount))
        entry_amount.delete(0, tk.END)
        entry_desc.delete(0, tk.END)
        messagebox.showinfo("Успешно", f"Доход '{description}' на {amount} добавлен")
    except ValueError:
        messagebox.showerror("Ошибка", "Введите корректное число")

def add_expense():
    try:
        amount = float(entry_amount.get())
        description = entry_desc.get()
        finance_data["Расходы"].append((description, amount))
        entry_amount.delete(0, tk.END)
        entry_desc.delete(0, tk.END)
        messagebox.showinfo("Успешно", f"Расход '{description}' на {amount} добавлен")
    except ValueError:
        messagebox.showerror("Ошибка", "Введите корректное число")

def show_report():
    income_total = sum([x[1] for x in finance_data["Доходы"]])
    expense_total = sum([x[1] for x in finance_data["Расходы"]])
    balance = income_total - expense_total

    report_text = "=== Финансовый отчет ===\n\n"
    report_text += "Доходы:\n"
    for desc, amount in finance_data["Доходы"]:
        report_text += f"{desc}: {amount}\n"

    report_text += f"Общий доход: {income_total}\n\n"

    report_text += "Расходы:\n"
    for desc, amount in finance_data["Расходы"]:
        report_text += f"{desc}: {amount}\n"

    report_text += f"Общие расходы: {expense_total}\n\n"
    report_text += f"Баланс: {balance}"

    report_window = tk.Toplevel(root)
    report_window.title("Финансовый отчет")
    report_label = tk.Label(report_window, text=report_text, justify="left", font=("Arial", 12))
    report_label.pack(padx=10, pady=10)

# --- GUI ---
root = tk.Tk()
root.title("Бухгалтерия и финансы")

tk.Label(root, text="Описание операции:").grid(row=0, column=0, padx=5, pady=5)
entry_desc = tk.Entry(root, width=30)
entry_desc.grid(row=0, column=1, padx=5, pady=5)

tk.Label(root, text="Сумма:").grid(row=1, column=0, padx=5, pady=5)
entry_amount = tk.Entry(root, width=30)
entry_amount.grid(row=1, column=1, padx=5, pady=5)

btn_add_income = tk.Button(root, text="Добавить доход", width=20, command=add_income)
btn_add_income.grid(row=2, column=0, padx=5, pady=10)

btn_add_expense = tk.Button(root, text="Добавить расход", width=20, command=add_expense)
btn_add_expense.grid(row=2, column=1, padx=5, pady=10)

btn_show_report = tk.Button(root, text="Показать отчет", width=20, command=show_report)
btn_show_report.grid(row=3, column=0, columnspan=2, pady=15)

root.mainloop()
