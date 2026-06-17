import tkinter as tk
from tkinter import ttk
import psutil

def update():
    try:
        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory()
        disk = psutil.disk_usage('/')

        cpu_label.config(text=f"CPU: {cpu}%")
        cpu_bar['value'] = cpu

        if cpu < 30:
            cpu_status.config(text="Норма", fg="green")
        elif cpu < 70:
            cpu_status.config(text="Средняя", fg="orange")
        else:
            cpu_status.config(text="Высокая", fg="red")

        ram_label.config(text=f"Загрузка: {ram.percent}%")
        ram_bar['value'] = ram.percent

        ram_total.config(text=f"Всего: {round(ram.total / 1024 ** 3, 1)} ГБ")
        ram_used.config(text=f"Используется: {round(ram.used / 1024 ** 3, 1)} ГБ")
        ram_free.config(text=f"Свободно: {round(ram.free / 1024 ** 3, 1)} ГБ")

        if ram.percent < 50:
            ram_status.config(text="Нормально", fg="green")
        elif ram.percent < 80:
            ram_status.config(text="Средняя нагрузка", fg="orange")
        else:
            ram_status.config(text="Высокая нагрузка", fg="red")

        disk_label.config(text=f"Загрузка: {disk.percent}%")
        disk_bar['value'] = disk.percent

        disk_total.config(text=f"Всего: {round(disk.total / 1024 ** 3, 1)} ГБ")
        disk_used.config(text=f"Занято: {round(disk.used / 1024 ** 3, 1)} ГБ")
        disk_free.config(text=f"Свободно: {round(disk.free / 1024 ** 3, 1)} ГБ")

        if disk.percent < 70:
            disk_status.config(text="Нормально", fg="green")
        elif disk.percent < 90:
            disk_status.config(text="Стоит очистить диск", fg="orange")
        else:
            disk_status.config(text="Критически мало места", fg="red")

        status.config(text="Готов")

    except:
        status.config(text="Ошибка")

root = tk.Tk()
root.title("Монитор")
root.geometry("400x600")

tk.Label(root, text="СИСТЕМНЫЙ МОНИТОР", font=("Arial", 12, "bold")).pack(pady=10)

frame = tk.LabelFrame(root, text="CPU")
frame.pack(fill="x", padx=10, pady=5)

cpu_label = tk.Label(frame, text="CPU: 0%", font=("Arial", 14))
cpu_label.pack()

cpu_bar = ttk.Progressbar(frame, length=350)
cpu_bar.pack(pady=5)

cpu_status = tk.Label(frame, text="Ожидание")
cpu_status.pack()

frame = tk.LabelFrame(root, text="RAM")
frame.pack(fill="x", padx=10, pady=5)

ram_label = tk.Label(frame, text="Загрузка: 0%", font=("Arial", 12))
ram_label.pack()

ram_bar = ttk.Progressbar(frame, length=350)
ram_bar.pack(pady=5)

ram_total = tk.Label(frame, text="Всего: 0 ГБ")
ram_total.pack()
ram_used = tk.Label(frame, text="Используется: 0 ГБ")
ram_used.pack()
ram_free = tk.Label(frame, text="Свободно: 0 ГБ")
ram_free.pack()
ram_status = tk.Label(frame, text="Ожидание")
ram_status.pack()

frame = tk.LabelFrame(root, text="DISK")
frame.pack(fill="x", padx=10, pady=5)

disk_label = tk.Label(frame, text="Загрузка: 0%", font=("Arial", 12))
disk_label.pack()

disk_bar = ttk.Progressbar(frame, length=350)
disk_bar.pack(pady=5)

disk_total = tk.Label(frame, text="Всего: 0 ГБ")
disk_total.pack()
disk_used = tk.Label(frame, text="Занято: 0 ГБ")
disk_used.pack()
disk_free = tk.Label(frame, text="Свободно: 0 ГБ")
disk_free.pack()
disk_status = tk.Label(frame, text="Ожидание")
disk_status.pack()

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Обновить", command=update, width=10).pack(side="left", padx=5)

status = tk.Label(root, text="Готов", relief="sunken", anchor="w")
status.pack(side="bottom", fill="x")

update()
root.mainloop()
