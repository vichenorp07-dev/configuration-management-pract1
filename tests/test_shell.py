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

    def test_commands(self):
        self.assertEqual(self.shell.execute('ls'), 'a')
        self.shell.execute('cd a')
        self.assertEqual(self.shell.execute('ls'), 'f')
        self.assertTrue(self.shell.execute('who'))
        self.assertTrue(self.shell.execute('uname -a'))
        with self.assertRaises(ValueError):
            self.shell.execute('unknown')
        with self.assertRaises(ValueError):
            self.shell.execute('cd missing')

    def test_reset(self):
        self.shell.execute('vfs-init')
        self.assertEqual(load(self.path), {'/': None})

    def test_rm(self):
        self.shell.execute('rm /a/f')
        self.assertEqual(self.shell.execute('ls /a'), '')
        with self.assertRaises(ValueError):
            self.shell.execute('rm /a')
        self.shell.execute('rm -r /a')
        self.assertEqual(self.shell.execute('ls'), '')
        self.assertEqual(self.path.read_text(), self.original)

    def test_script(self):
        path = self.path.with_suffix('.txt')
        path.write_text('# comment\nls # comment\n\nexit\n')
        self.assertEqual(startup(path), ['ls', 'exit'])
