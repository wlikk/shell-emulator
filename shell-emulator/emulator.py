import tkinter as tk
from tkinter import scrolledtext

class ShellEmulator:
    def __init__(self, root, vfs_name="MyVFS"):
        self.root = root
        self.root.title(f"Shell Emulator - {vfs_name}")
        self.vfs_name = vfs_name

        # История команд
        self.history = []

        # Окно вывода
        self.output = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=20, width=80, state="disabled")
        self.output.pack(padx=10, pady=10)

        # Поле ввода
        self.entry = tk.Entry(root, width=80)
        self.entry.pack(padx=10, pady=(0, 10))
        self.entry.bind("<Return>", self.handle_command)

        self.print_output(f"Добро пожаловать в эмулятор оболочки {self.vfs_name}!\nВведите команду:")

    def print_output(self, text):
        self.output.configure(state="normal")
        self.output.insert(tk.END, text + "\n")
        self.output.configure(state="disabled")
        self.output.see(tk.END)

    def handle_command(self, event=None):
        command_line = self.entry.get().strip()
        self.entry.delete(0, tk.END)

        if not command_line:
            return

        self.print_output(f"> {command_line}")
        self.history.append(command_line)

        parts = command_line.split()
        cmd = parts[0]
        args = parts[1:]

        # Обработка команд
        if cmd == "exit":
            self.print_output("Выход из эмулятора...")
            self.root.quit()

        elif cmd == "ls":
            self.print_output(f"[Заглушка] Выполнена команда: ls, аргументы: {args}")

        elif cmd == "cd":
            self.print_output(f"[Заглушка] Выполнена команда: cd, аргументы: {args}")

        else:
            self.print_output(f"Ошибка: неизвестная команда '{cmd}'")


if __name__ == "__main__":
    root = tk.Tk()
    app = ShellEmulator(root, vfs_name="DemoVFS")
    root.mainloop()
