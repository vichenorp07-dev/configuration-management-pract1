"""GUI REPL prototype for practical work, variant 24."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk


VFS_NAME = "VFS"


class Shell:
    """Implement the stage 1 command parser and stub commands."""

    def __init__(self) -> None:
        """Initialize the shell."""
        self.running = True

    def execute(self, line: str) -> str:
        """Parse one line and execute a supported command."""
        parts = line.strip().split()

        if not parts:
            return ""

        command = parts[0]
        arguments = parts[1:]

        if command == "exit":
            if arguments:
                return "error: exit does not accept arguments"
            self.running = False
            return "exit"

        if command in {"ls", "cd"}:
            if len(arguments) > 10:
                return "error: too many arguments"
            return f"{command}: {' '.join(arguments)}".rstrip()

        return f"error: unknown command '{command}'"


class Application:
    """Display the shell prototype in a graphical interface."""

    def __init__(self) -> None:
        """Create the application window."""
        self.shell = Shell()
        self.root = tk.Tk()
        self.root.title(f"VFS - {VFS_NAME}")
        self.root.geometry("760x460")

        self.output = tk.Text(
            self.root,
            state="disabled",
            wrap="word",
            font=("TkFixedFont", 11),
        )
        self.output.pack(fill="both", expand=True, padx=10, pady=10)

        frame = ttk.Frame(self.root)
        frame.pack(fill="x", padx=10, pady=(0, 10))

        self.entry = ttk.Entry(frame)
        self.entry.pack(side="left", fill="x", expand=True)
        self.entry.bind("<Return>", self.submit)
        self.entry.focus_set()

        ttk.Button(frame, text="Выполнить", command=self.submit).pack(
            side="left", padx=(8, 0)
        )

        self.write(f"VFS: {VFS_NAME}")
        self.write("Доступные команды: ls, cd, exit")

    def write(self, text: str) -> None:
        """Append text to the output area."""
        self.output.configure(state="normal")
        self.output.insert("end", text + "\n")
        self.output.see("end")
        self.output.configure(state="disabled")

    def submit(self, _event: object | None = None) -> None:
        """Execute the command entered by the user."""
        line = self.entry.get()
        self.entry.delete(0, "end")

        if not line.strip():
            return

        self.write(f"> {line}")
        result = self.shell.execute(line)

        if result:
            self.write(result)

        if not self.shell.running:
            self.root.after(100, self.root.destroy)

    def run(self) -> None:
        """Start the GUI event loop."""
        self.root.mainloop()


def main() -> None:
    """Start the stage 1 application."""
    Application().run()


if __name__ == "__main__":
    main()
