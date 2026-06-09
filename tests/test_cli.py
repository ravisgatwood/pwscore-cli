import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout

from pwscore.cli import main, read_password


class ReadPasswordTests(unittest.TestCase):
    def test_strips_line_ending(self):
        self.assertEqual(read_password(io.StringIO('secret\n')), 'secret')

    def test_keeps_spaces(self):
        self.assertEqual(read_password(io.StringIO('two words\n')), 'two words')

    def test_empty_stream(self):
        self.assertEqual(read_password(io.StringIO('')), '')


class MainTests(unittest.TestCase):
    def run_main(self, argv, text):
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(argv, stdin=io.StringIO(text))
        return code, out.getvalue(), err.getvalue()

    def test_text_output(self):
        code, out, err = self.run_main(['--stdin'], 'abc\n')
        self.assertEqual(code, 0)
        self.assertIn('score: 16/100 (weak)', out)
        self.assertEqual(err, '')

    def test_json_output(self):
        code, out, err = self.run_main(['--stdin', '--json'], 'abc\n')
        payload = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(payload['score'], 16)
        self.assertEqual(payload['classes'], ['lower'])
        self.assertEqual(err, '')

    def test_empty_input_returns_one(self):
        code, out, err = self.run_main(['--stdin'], '\n')
        self.assertEqual(code, 1)
        self.assertEqual(out, '')
        self.assertIn('empty input', err)

    def test_min_score_returns_three(self):
        code, out, err = self.run_main(['--stdin', '--min-score', '80'], 'abc\n')
        self.assertEqual(code, 3)
        self.assertIn('score: 16/100', out)
        self.assertEqual(err, '')

    def test_missing_stdin_flag_exits(self):
        with redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as ctx:
                main([], stdin=io.StringIO('abc'))
        self.assertEqual(ctx.exception.code, 2)


if __name__ == '__main__':
    unittest.main()
