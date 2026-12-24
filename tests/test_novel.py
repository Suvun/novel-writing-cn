"""Exercise the installed command-line interface using an invented chapter."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'novel-writing-cn'
BOOK = ROOT / 'examples'
TEXT = BOOK / '正文' / '第001章.md'
LEDGER = SKILL / 'assets' / '账本-示例.json'


class TestNovel(unittest.TestCase):
    def cli(self, name, *args, code=0):
        cmd = [sys.executable, '-B', str(SKILL / 'scripts' / (name + '.py')), *map(str, args)]
        result = subprocess.run(cmd, capture_output=True, encoding='utf-8')
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_short_chapter(self):
        data = json.loads(self.cli('check_chapter', TEXT, '--book', BOOK, '--json'))
        self.assertEqual(data['han'], 58)
        self.assertEqual(data['dialogue_line_pct'], 50)
        self.assertIn('低于 1800', self.cli('check_chapter', TEXT, code=1))

    def test_quotes_and_state(self):
        self.assertIn('错误 0', self.cli('ledger', 'check', LEDGER, '--dir', TEXT.parent))
        prior = self.cli('ledger', 'brief', LEDGER, 1)
        self.assertIn('船票张数：3', prior)
        self.assertNotIn('F1', prior)
        later = self.cli('ledger', 'brief', LEDGER, 2)
        for word in ('船票张数：2', '本章到期', '阿渡（推断', 'F1'):
            self.assertIn(word, later)
        self.assertIn('3 → 2', self.cli('ledger', 'render', LEDGER))

    def test_inconsistent_ledger(self):
        with tempfile.TemporaryDirectory() as folder:
            changed = Path(folder) / '新账本.json'
            book = json.loads(LEDGER.read_text(encoding='utf-8'))
            book['章节'][0]['变更'][0].update(旧=7, 摘录='这句在原文并不存在')
            changed.write_text(json.dumps(book), encoding='utf-8')
            report = self.cli('ledger', 'check', changed, '--dir', TEXT.parent, code=1)
            self.assertIn('旧值是 7', report)
            self.assertIn('摘录在正文里找不到', report)

    def test_edit(self):
        with tempfile.TemporaryDirectory() as folder:
            changed = Path(folder) / '改后.md'
            changed.write_text(TEXT.read_text(encoding='utf-8').replace('两张', '三张').replace('没写', '写'), encoding='utf-8')
            report = self.cli('diff_guard', TEXT, changed)
            self.assertIn('数字变了', report)
            self.assertIn('否定词从 1 个变成 0 个', report)

    def test_draft_marker(self):
        with tempfile.TemporaryDirectory() as folder:
            changed = Path(folder) / '草稿.md'
            changed.write_text(TEXT.read_text(encoding='utf-8') + '【待补一处】', encoding='utf-8')
            self.assertIn('草稿残留', self.cli('check_chapter', changed, '--book', BOOK, code=1))


if __name__ == '__main__':
    unittest.main()
