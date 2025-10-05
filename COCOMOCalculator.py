import tkinter as tk
from tkinter import ttk, messagebox
import math


class COCOMOCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("COCOMO калькулятор (базовий рівень)")
        self.root.geometry("480x400")
        self.root.resizable(False, False)

        # ---- Таблиця коефіцієнтів ----
        self.model_table = {
            "Розповсюджений (Organic)": [2.4, 1.05, 2.5, 0.38],
            "Напівнезалежний (Semi-detached)": [3.0, 1.12, 2.5, 0.35],
            "Вбудований (Embedded)": [3.6, 1.20, 2.5, 0.32]
        }

        # ---- Інтерфейс ----
        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(self.root, text="COCOMO калькулятор", font=("Arial", 18, "bold"))
        title.pack(pady=10)

        frame_input = tk.Frame(self.root)
        frame_input.pack(pady=15)

        tk.Label(frame_input, text="Розмір проекту (KLOC):", font=("Arial", 12)).grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_size = tk.Entry(frame_input, width=10, font=("Arial", 12))
        self.entry_size.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_input, text="Тип проекту:", font=("Arial", 12)).grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.combo_type = ttk.Combobox(frame_input, values=list(self.model_table.keys()), state="readonly", width=27)
        self.combo_type.grid(row=1, column=1, padx=5, pady=5)
        self.combo_type.current(0)

        btn_calc = tk.Button(self.root, text="Розрахувати", command=self.calculate, bg="#4CAF50", fg="white",
                             font=("Arial", 12), width=20)
        btn_calc.pack(pady=10)

        frame_result = tk.Frame(self.root)
        frame_result.pack(pady=10)

        self.lbl_effort = tk.Label(frame_result, text="", font=("Arial", 12))
        self.lbl_effort.pack(pady=5)

        self.lbl_time = tk.Label(frame_result, text="", font=("Arial", 12))
        self.lbl_time.pack(pady=5)

        self.lbl_persons = tk.Label(frame_result, text="", font=("Arial", 12))
        self.lbl_persons.pack(pady=5)

    # ---- Формули ----
    def calculate(self):
        try:
            code_size = float(self.entry_size.get())
            project_type = self.combo_type.get()

            a, b, c, d = self.model_table[project_type]

            # Трудомісткість (PM)
            PM = a * (code_size ** b)

            # Час розробки (TM)
            TM = c * (PM ** d)

            # Кількість розробників (SS)
            SS = PM / TM

            self.lbl_effort.config(text=f"Трудомісткість: {PM:.2f} люд./міс.")
            self.lbl_time.config(text=f"Час розробки: {TM:.2f} міс.")
            self.lbl_persons.config(text=f"Кількість розробників: {SS:.1f} осіб")

        except ValueError:
            messagebox.showerror("Помилка", "Будь ласка, введіть числове значення KLOC.")


# ---- Запуск ----
if __name__ == "__main__":
    root = tk.Tk()
    app = COCOMOCalculator(root)
    root.mainloop()
