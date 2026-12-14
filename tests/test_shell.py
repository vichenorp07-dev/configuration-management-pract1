"""Tests for the virtual shell."""
import tempfile
import unittest
from pathlib import Path
from src.shell import Shell
from src.config import startup
from src.vfs import load


class ShellTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'disk.json'
        self.original = '{" /":null,"/a":null,"/a/f":"YQ=="}'.replace(' /','/')
        self.path.write_text(self.original)
        self.shell = Shell(self.path)

    def test_reset(self):
        self.shell.execute('vfs-init')
        self.assertEqual(load(self.path), {'/': None})
