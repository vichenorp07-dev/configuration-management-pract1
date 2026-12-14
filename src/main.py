"""Tkinter REPL."""
import tkinter as tk
from src.shell import Shell


def launch(shell, title='VFS', startup=()):
    """Display a terminal and execute commands from its entry field."""
    root = tk.Tk()
    root.title(f'Emulator - {title}')
    log = tk.Text(root, width=80, height=24)
    log.pack(fill='both', expand=True)
    entry = tk.Entry(root)
    entry.pack(fill='x')

    def emit(message):
        log.insert('end', message + '\n')
        log.see('end')

    def submit(line):
        emit('$ ' + line)
        try:
            output = shell.execute(line)
            if output:
                emit(output)
        except (ValueError, OSError) as exc:
            emit('Error: ' + str(exc))
        if shell.closed:
            root.after_idle(root.destroy)

    def enter(event):
        line = entry.get()
        entry.delete(0, 'end')
        submit(line)

    entry.bind('<Return>', enter)
    entry.focus_set()
    for line in startup:
        if shell.closed:
            break
        submit(line)
    root.mainloop()


if __name__ == '__main__':
    launch(Shell())
