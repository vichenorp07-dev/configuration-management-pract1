"""Tests for REPL."""
import unittest
from src.shell import Shell


class ShellTest(unittest.TestCase):
    def test_commands(self):
        shell = Shell()
        self.assertEqual(shell.execute('ls  /'), 'ls /')
        with self.assertRaises(ValueError):
            shell.execute('bad')
        with self.assertRaises(ValueError):
            shell.execute('cd a b')
        shell.execute('exit')
        self.assertTrue(shell.closed)
