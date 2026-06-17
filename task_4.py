import tkinter as tk
from tkinter import messagebox
import requests


class App:
    def __init__(self, root):
        self.root = root
        root.title("GitHub API")
        root.geometry("600x550")

        tk.Label(root, text="GITHUB API", font=("Arial", 14, "bold")).pack(pady=10)

        input_frame = tk.Frame(root)
        input_frame.pack(pady=5)

        tk.Label(input_frame, text="Ввод:").pack(side="left", padx=5)
        self.input_entry = tk.Entry(input_frame, width=40)
        self.input_entry.pack(side="left", padx=5)

        f = tk.Frame(root)
        f.pack()

        btns = [
            ("1. Профиль пользователя", self.profile),
            ("2. Репозитории пользователя", self.repos),
            ("3. Поиск репозиториев", self.search),
            ("0. Выход", self.exit)
        ]

        for t, c in btns:
            bg = "lightcoral" if t == "0. Выход" else "SystemButtonFace"
            tk.Button(f, text=t, command=c, width=30, bg=bg).pack(pady=2)

        self.txt = tk.Text(root, height=18, width=65, font=("Courier", 10))
        self.txt.pack(pady=10)

        self.status = tk.Label(root, text="Готов", relief="sunken", anchor="w")
        self.status.pack(side="bottom", fill="x")

    def clear(self):
        self.txt.delete(1.0, tk.END)

    def get_user(self, name):
        try:
            r = requests.get(f"https://api.github.com/users/{name}")
            if r.status_code == 404:
                return None
            return r.json()
        except:
            return None

    def get_repos(self, name):
        try:
            r = requests.get(f"https://api.github.com/users/{name}/repos")
            if r.status_code != 200:
                return None
            return r.json()
        except:
            return None

    def search_repos(self, query):
        try:
            r = requests.get(f"https://api.github.com/search/repositories?q={query}")
            if r.status_code != 200:
                return None
            return r.json()
        except:
            return None

    def profile(self):
        name = self.input_entry.get().strip()
        if not name:
            messagebox.showwarning("Ошибка", "Введите имя пользователя")
            return

        self.status.config(text="Загрузка")
        self.root.update()

        user = self.get_user(name)

        if not user:
            messagebox.showerror("Ошибка", "Пользователь не найден")
            self.status.config(text="Готов")
            return

        self.clear()
        res = "\n" + "=" * 40 + "\n"
        res += "ПРОФИЛЬ\n"
        res += "=" * 40 + "\n"
        res += f"Имя: {user.get('name', '-')}\n"
        res += f"Логин: {user['login']}\n"
        res += f"Ссылка: {user['html_url']}\n"
        res += f"Репозиториев: {user['public_repos']}\n"
        res += f"Подписчиков: {user['followers']}\n"
        res += "=" * 40

        self.txt.insert(tk.END, res)
        self.status.config(text="Готов")
        self.input_entry.delete(0, tk.END)

    def repos(self):
        name = self.input_entry.get().strip()
        if not name:
            messagebox.showwarning("Ошибка", "Введите имя пользователя")
            return

        self.status.config(text="Загрузка")
        self.root.update()

        repos = self.get_repos(name)

        if not repos:
            messagebox.showerror("Ошибка", "Пользователь не найден")
            self.status.config(text="Готов")
            return

        self.clear()
        res = "\n" + "=" * 40 + "\n"
        res += "РЕПОЗИТОРИИ\n"
        res += "=" * 40 + "\n"

        for repo in repos[:20]:
            res += f"\nНазвание: {repo['name']}\n"
            res += f"Ссылка: {repo['html_url']}\n"
            res += f"Язык: {repo['language'] or 'Не указан'}\n"
            res += "-" * 30 + "\n"

        self.txt.insert(tk.END, res)
        self.status.config(text="Готов")
        self.input_entry.delete(0, tk.END)

    def search(self):
        query = self.input_entry.get().strip()
        if not query:
            messagebox.showwarning("Ошибка", "Введите поисковый запрос")
            return

        self.status.config(text="Поиск")
        self.root.update()

        data = self.search_repos(query)

        if not data:
            messagebox.showerror("Ошибка", "Ничего не найдено")
            self.status.config(text="Готов")
            return

        self.clear()
        res = f"\nНайдено: {data['total_count']}\n"
        res += "-" * 40 + "\n"

        for repo in data['items'][:10]:
            res += f"\n{repo['name']}\n"
            res += f"Автор: {repo['owner']['login']}\n"
            res += f"Ссылка: {repo['html_url']}\n"
            res += f"Язык: {repo['language'] or 'Не указан'}\n"
            res += f"Звезд: {repo['stargazers_count']}\n"
            res += "-" * 30 + "\n"

        self.txt.insert(tk.END, res)
        self.status.config(text="Готов")
        self.input_entry.delete(0, tk.END)

    def exit(self):
        if messagebox.askokcancel("Выход", "Вы уверены?"):
            self.root.destroy()


root = tk.Tk()
App(root)
root.mainloop()
