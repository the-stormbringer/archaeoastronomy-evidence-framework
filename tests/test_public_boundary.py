"""Synthetic publication-boundary failures; no private payload fixtures."""
from pathlib import Path
import json
import subprocess
import tempfile
import unittest
from scripts.check_public_boundary import path_errors, content_errors, check


class BoundaryTests(unittest.TestCase):
    def test_forbidden_paths(self):
        for name in ['private/note.md', 'data/table.csv', 'drafts/file.md', '../escape.py', '/absolute.py', 'image.png']:
            with self.subTest(name=name): self.assertTrue(path_errors(name))
    def test_symlink(self): self.assertTrue(path_errors('example.py', '120000'))
    def test_allowed_path(self): self.assertEqual(path_errors('framework/example.py'), [])
    def test_binary(self): self.assertTrue(content_errors('x.py', b'\x00\xff'))
    def test_oversize(self): self.assertTrue(content_errors('x.md', b'x' * 200001))
    def test_private_markers(self):
        for text in ['# ' + 'Abstract\n', '/' + 'home/example/file', 'Nab' + 'ta']:
            self.assertTrue(content_errors('x.md', text.encode()))
    def test_index_not_worktree_controls_staged_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = Path(tmp)
            def git(*args): subprocess.run(['git', '-C', str(r), *args], check=True, capture_output=True)
            git('init')
            (r/'public-files.json').write_text(json.dumps({'files':['public-files.json','safe.md']}))
            (r/'safe.md').write_text('Public technical documentation.\n')
            git('add', 'public-files.json', 'safe.md')
            self.assertEqual(check(r, staged=True), [])
            (r/'safe.md').write_text('# ' + 'Abstract\n'); git('add','safe.md')
            (r/'safe.md').write_text('Clean working copy cannot hide unsafe index.\n')
            self.assertTrue(check(r, staged=True))
    def test_unlisted_file_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = Path(tmp)
            subprocess.run(['git','init',str(r)],check=True,capture_output=True)
            (r/'public-files.json').write_text(json.dumps({'files':['public-files.json']}))
            (r/'extra.md').write_text('Not approved for export.')
            subprocess.run(['git','-C',str(r),'add','.'],check=True,capture_output=True)
            self.assertTrue(any('unlisted' in x for x in check(r, staged=True)))


if __name__ == '__main__': unittest.main()
