import tkinter as tk
from tkinter import messagebox
import requests

urls = [
    "https://github.com/",
    "https://www.binance.com/en",
    "https://tomtit.tomsk.ru/",
    "https://jsonplaceholder.typicode.com/",
    "https://moodle.tomtit-tomsk.ru/"
]


def get_status_description(status_code):
    if status_code == 200:
        return "доступен"
    elif status_code == 403:
        return "вход запрещен"
    elif status_code == 404:
        return "не найден"
    elif 500 <= status_code < 600:
        return "ошибка сервера"
    else:
        return "неизвестный статус"


class CheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Проверка сайтов")
        self.root.geometry("500x450")

        tk.Label(root, text="Проверка доступности веб-сайтов",
                 font=("Arial", 14, "bold")).pack(pady=10)

        tk.Label(root, text="Список сайтов:").pack(anchor="w", padx=10)

        self.listbox = tk.Listbox(root, height=6, width=60)
        self.listbox.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

        for url in urls:
            self.listbox.insert(tk.END, url)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        self.btn_check = tk.Button(btn_frame, text="Проверить все",
                                   command=self.check_all, width=15)
        self.btn_check.pack(pady=5)


        tk.Label(root, text="Результаты:").pack(anchor="w", padx=10)

        self.result_text = tk.Text(root, height=12, width=60, wrap=tk.WORD)
        self.result_text.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

        self.status_label = tk.Label(root, text="Готов", relief=tk.SUNKEN, anchor="w")
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)

        self.result_text.tag_config("good", foreground="green")
        self.result_text.tag_config("bad", foreground="red")
        self.result_text.tag_config("info", foreground="blue")

    def log(self, message, tag=None):
        self.result_text.insert(tk.END, message + "\n")
        self.result_text.see(tk.END)

        if tag:
            self.result_text.tag_add(tag, "end-2l", "end-1l")

    def check_all(self):
        if self.listbox.size() == 0:
            messagebox.showinfo("Информация", "Список сайтов пуст")
            return

        self.status_label.config(text="Проверка")
        self.log("=" * 50, "info")
        self.log("Начинается проверка сайтов", "info")

        self.root.update()

        all_urls = list(self.listbox.get(0, tk.END))

        for url in all_urls:
            self.status_label.config(text=f"Проверяю: {url}")
            self.root.update()

            try:
                response = requests.get(url, timeout=10)
                status = get_status_description(response.status_code)
                result = f"{url} – {status} – {response.status_code}"
                tag = "good" if response.status_code == 200 else "bad"
            except requests.exceptions.ConnectionError:
                result = f"{url} – не доступен – ошибка соединения"
                tag = "bad"
            except Exception as e:
                result = f"{url} – не доступен – {str(e)[:50]}"
                tag = "bad"

            self.log(result, tag)

        self.check_complete()

    def check_complete(self):
        self.log("=" * 50, "info")
        self.log("Проверка завершена!", "good")
        self.status_label.config(text="Готов")


def main():
    root = tk.Tk()
    app = CheckerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
