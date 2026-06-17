import tkinter as tk
from tkinter import messagebox
import requests
import json
import os

URL = "https://www.cbr-xml-daily.ru/daily_json.js"
FILE = "resourse/save.json"


def get_currency():
    try:
        return requests.get(URL).json().get("Valute", {})
    except:
        return None


def load_groups():
    if os.path.exists(FILE):
        with open(FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def save_groups(groups):
    with open(FILE, 'w', encoding='utf-8') as f:
        json.dump(groups, f)


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Курсы валют")
        self.root.geometry("500x600")

        self.curr = get_currency()
        if not self.curr:
            messagebox.showerror("Ошибка", "Нет интернета")
            root.destroy()
            return

        self.groups = load_groups()
        self.selected_group = None
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="КУРСЫ ВАЛЮТ", font=("Arial", 14, "bold")).pack(pady=10)

        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=5)

        tk.Label(input_frame, text="Ввод:").pack(side="left", padx=5)
        self.input_entry = tk.Entry(input_frame, width=25)
        self.input_entry.pack(side="left", padx=5)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=5)

        btns = [
            ("1. Все валюты", self.show_all),
            ("2. Курс по коду", self.show_one),
            ("3. Мои группы", self.show_groups),
            ("4. Создать группу", self.create_group),
            ("5. Выбрать группу", self.select_group),
            ("6. Добавить валюту", self.add_to_group),
            ("7. Удалить валюту", self.remove_from_group),
            ("8. Курсы из группы", self.group_rates),
            ("0. Выход", self.exit_app)
        ]

        for text, cmd in btns:
            tk.Button(btn_frame, text=text, command=cmd, width=20).pack(pady=1)

        self.text = tk.Text(self.root, height=15, width=60, font=("Courier", 10))
        self.text.pack(pady=10)

        self.status = tk.Label(self.root, text="Готов", relief="sunken", anchor="w")
        self.status.pack(side="bottom", fill="x")

    def show_all(self):
        self.text.delete(1.0, tk.END)
        res = "\nВСЕ ВАЛЮТЫ:\n" + "-" * 40 + "\n"
        for code, info in self.curr.items():
            res += f"{code}: {info['Value']:.2f} руб.\n"
        self.text.insert(tk.END, res)

    def show_one(self):
        code = self.input_entry.get().strip().upper()
        if code and code in self.curr:
            info = self.curr[code]
            self.text.delete(1.0, tk.END)
            self.text.insert(tk.END, f"{code}: {info['Value']:.2f} руб.\n{info['Name']}")
            self.input_entry.delete(0, tk.END)
        elif code:
            messagebox.showerror("Ошибка", "Валюта не найдена")
        else:
            messagebox.showwarning("Ошибка", "Введите код валюты")

    def show_groups(self):
        self.text.delete(1.0, tk.END)
        if not self.groups:
            self.text.insert(tk.END, "Нет групп")
            return
        res = "\nГРУППЫ:\n" + "-" * 30 + "\n"
        for name, vals in self.groups.items():
            res += f"{name}: {', '.join(vals) if vals else 'пусто'}\n"
        self.text.insert(tk.END, res)

    def create_group(self):
        name = self.input_entry.get().strip()
        if name:
            if name in self.groups:
                messagebox.showwarning("Ошибка", "Уже есть")
            else:
                self.groups[name] = []
                save_groups(self.groups)
                self.status.config(text=f"Группа '{name}' создана")
                self.input_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Ошибка", "Введите название группы")

    def select_group(self):
        if not self.groups:
            messagebox.showinfo("Инфо", "Нет групп")
            return

        name = self.input_entry.get().strip()
        if name in self.groups:
            self.selected_group = name
            self.status.config(text=f"Выбрана группа: {name}")
            self.input_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Ошибка", "Группа не найдена")

    def add_to_group(self):
        if not self.selected_group:
            messagebox.showinfo("Инфо", "Сначала выберите группу (кнопка 5)")
            return

        code = self.input_entry.get().strip().upper()
        if code:
            if code in self.curr:
                if code not in self.groups[self.selected_group]:
                    self.groups[self.selected_group].append(code)
                    save_groups(self.groups)
                    self.status.config(text=f"{code} добавлена в {self.selected_group}")
                    self.input_entry.delete(0, tk.END)
                else:
                    messagebox.showwarning("Ошибка", "Уже есть в группе")
            else:
                messagebox.showerror("Ошибка", "Нет такой валюты")
        else:
            messagebox.showwarning("Ошибка", "Введите код валюты")

    def remove_from_group(self):
        if not self.selected_group:
            messagebox.showinfo("Инфо", "Сначала выберите группу (кнопка 5)")
            return

        code = self.input_entry.get().strip().upper()
        if code:
            if code in self.groups[self.selected_group]:
                self.groups[self.selected_group].remove(code)
                save_groups(self.groups)
                self.status.config(text=f"{code} удалена из {self.selected_group}")
                self.input_entry.delete(0, tk.END)
            else:
                messagebox.showwarning("Ошибка", "Нет в группе")
        else:
            messagebox.showwarning("Ошибка", "Введите код валюты")

    def group_rates(self):
        if not self.selected_group:
            messagebox.showinfo("Инфо", "Сначала выберите группу (кнопка 5)")
            return

        vals = self.groups[self.selected_group]
        self.text.delete(1.0, tk.END)
        if not vals:
            self.text.insert(tk.END, "Группа пуста")
            return
        res = f"\nКУРСЫ В ГРУППЕ '{self.selected_group}':\n" + "-" * 40 + "\n"
        for code in vals:
            if code in self.curr:
                res += f"{code}: {self.curr[code]['Value']:.2f} руб.\n"
            else:
                res += f"{code}: не найдена\n"
        self.text.insert(tk.END, res)

    def exit_app(self):
        if messagebox.askokcancel("Выход", "Вы уверены?"):
            self.root.destroy()


root = tk.Tk()
App(root)
root.mainloop()
