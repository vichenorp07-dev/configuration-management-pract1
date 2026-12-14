"""Command-line configuration and startup script parsing."""
import argparse
from pathlib import Path


def settings(argv=None):
    """Read paths from command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--vfs', type=Path, default=Path('examples/min.json'))
    parser.add_argument('--script', type=Path)
    return parser.parse_args(argv)


def startup(path):
    """Return nonempty script commands, ignoring Python-style comments."""
    if path is None:
        return []
    return [line for raw in path.read_text(encoding='utf-8').splitlines()
            if (line := raw.split('#', 1)[0].strip())]
