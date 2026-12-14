"""Shell command dispatcher."""
class Shell:
    """Minimal shell with whitespace parsing."""

    def __init__(self):
        self.closed = False

    def execute(self, line):
        """Return command output or raise a descriptive error."""
        parts = line.split()
        if not parts:
            return ''
        name, *args = parts
        if name == 'exit':
            if args:
                raise ValueError('exit: no arguments expected')
            self.closed = True
            return ''
        if name not in ('ls', 'cd'):
            raise ValueError(f'unknown command: {name}')
        if len(args) > 1:
            raise ValueError(f'{name}: too many arguments')
        return ' '.join([name, *args])
