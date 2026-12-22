import ast
from pathlib import Path
import unittest
from unittest.mock import Mock

def definitions(*names, **environment):
    # Load actual production definitions without starting the desktop UI.
    path = Path(__file__).with_name('main.py')
    tree = ast.parse(path.read_text(encoding='utf-8'))
    selected = [node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in names]
    if len(selected) != len(names):
        raise AssertionError('A production definition is missing')
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(path), 'exec'), environment)
    return environment

class ClickTests(unittest.TestCase):
    def setUp(self):
        self.env=definitions('start_clicking','stop_clicking','update_interval','on_close',
            clicking=False, click_interval=0.1, status_label=Mock(), entry=Mock(), root=Mock())
    def test_start_stop_close(self):
        self.env['start_clicking']()
        self.assertTrue(self.env['clicking'])
        self.env['stop_clicking']()
        self.assertFalse(self.env['clicking'])
        self.env['start_clicking']()
        self.env['on_close']()
        self.assertFalse(self.env['clicking'])
        self.env['root'].destroy.assert_called_once()
    def test_valid_interval(self):
        self.env['entry'].get.return_value='0.25'
        self.env['update_interval']()
        self.assertEqual(self.env['click_interval'],0.25)
    def test_invalid_intervals_keep_previous_value(self):
        for value in ('0','-1','abc'):
            with self.subTest(value=value):
                self.env['entry'].get.return_value=value
                self.env['update_interval']()
                self.assertEqual(self.env['click_interval'],0.1)
                self.assertIn('エラー', self.env['status_label'].config.call_args.kwargs['text'])
