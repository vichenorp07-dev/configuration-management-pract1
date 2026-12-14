"""Virtual shell commands."""
import getpass
import platform
import posixpath
from src.vfs import load, normalize, reset


class Shell:
    """Execute commands using an in-memory virtual filesystem."""

    def __init__(self, path):
        self.closed = False
        self.path = path
        self.files = load(path)
        self.cwd = '/'

    def directory(self, name):
        """Resolve a directory or report an invalid path."""
        path = normalize(name, self.cwd)
        if path not in self.files or self.files[path] is not None:
            raise ValueError('not a directory: ' + path)
        return path

    def ls(self, args):
        """List direct children of the requested directory."""
        if len(args) > 1:
            raise ValueError('ls: too many arguments')
        path = normalize(args[0], self.cwd) if args else self.cwd
        if path not in self.files:
            raise ValueError('not found: ' + path)
        if self.files[path] is not None:
            return posixpath.basename(path)
        return '  '.join(sorted(posixpath.basename(name)
                                for name in self.files if name != path
                                and posixpath.dirname(name) == path))

    def cd(self, args):
        """Change virtual current directory."""
        if len(args) > 1:
            raise ValueError('cd: too many arguments')
        self.cwd = self.directory(args[0] if args else '/')
        return ''

    def no_args(self, name, args):
        """Handle commands that accept no arguments."""
        if args:
            raise ValueError(name + ': no arguments expected')
        if name == 'exit':
            self.closed = True
            return ''
        if name == 'who':
            return getpass.getuser()
        self.files = reset(self.path)
        self.cwd = '/'
        return 'VFS reset'

    def uname(self, args):
        """Show host system information."""
        options = {
            '': platform.system, '-s': platform.system,
            '-n': platform.node, '-r': platform.release,
            '-m': platform.machine, '-a': platform.platform,
        }
        key = ' '.join(args)
        if key not in options:
            raise ValueError('uname: unsupported option')
        return options[key]()

    def execute(self, line):
        """Dispatch a whitespace-separated command."""
        parts = line.split()
        if not parts:
            return ''
        name, *args = parts
        if name in ('exit', 'who', 'vfs-init'):
            return self.no_args(name, args)
        handlers = {'ls': self.ls, 'cd': self.cd, 'uname': self.uname,
                    'rm': self.rm}
        if name not in handlers:
            raise ValueError('unknown command: ' + name)
        return handlers[name](args)

    def rm(self, args):
        """Remove files or recursively remove directories in memory."""
        recursive = bool(args and args[0] == '-r')
        targets = args[1:] if recursive else args
        if not targets or any(name.startswith('-') for name in targets):
            raise ValueError('usage: rm [-r] path ...')
        for name in targets:
            path = normalize(name, self.cwd)
            self.remove(path, recursive)
        return ''

    def remove(self, path, recursive):
        """Remove a validated target and its descendants."""
        if path not in self.files:
            raise ValueError('not found: ' + path)
        if path == '/' or self.cwd == path or self.cwd.startswith(path + '/'):
            raise ValueError('cannot remove current directory or ancestor')
        if self.files[path] is None and not recursive:
            raise ValueError('directory requires -r')
        for name in list(self.files):
            if name == path or name.startswith(path + '/'):
                del self.files[name]
