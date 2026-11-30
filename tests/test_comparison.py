"""Invented examples exercising the public comparison contract."""
from pathlib import Path
import tempfile
import unittest
from framework.comparison import compare_table


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.a, self.b = (Path(self.tmp.name) / x for x in ('a.csv', 'b.csv'))
        self.a.write_text('id,value,other\nitem,10.0,20.0\n')
        self.rule = {'file': 'toy.csv', 'columns': ['value'], 'absolute': 0.01}

    def compare(self, text=None, name='toy.csv', rule=True):
        if text is not None: self.b.write_text(text)
        return compare_table(self.a, self.b, name, self.rule if rule else None)

    def test_missing_output(self): self.assertFalse(self.compare()['agreement'])
    def test_exact(self): self.assertTrue(self.compare(self.a.read_text(), rule=False)['agreement'])
    def test_scoped_tolerance(self): self.assertTrue(self.compare('id,value,other\nitem,10.005,20.0\n')['agreement'])
    def test_wrong_column(self): self.assertFalse(self.compare('id,value,other\nitem,10.0,20.005\n')['agreement'])
    def test_wrong_table(self): self.assertFalse(self.compare('id,value,other\nitem,10.005,20.0\n', name='other.csv')['agreement'])
    def test_outside_tolerance(self): self.assertFalse(self.compare('id,value,other\nitem,10.1,20.0\n')['agreement'])
    def test_identity_change(self): self.assertFalse(self.compare('id,value,other\nchanged,10.0,20.0\n')['agreement'])
    def test_missing_row(self): self.assertFalse(self.compare('id,value,other\n')['agreement'])
    def test_ragged_row(self): self.assertFalse(self.compare('id,value,other\nitem,10.0\n')['agreement'])
    def test_nonfinite_even_when_equal(self):
        self.a.write_text('id,value,other\nitem,nan,20.0\n')
        self.assertFalse(self.compare(self.a.read_text())['agreement'])
    def test_missing_tolerance_column(self):
        self.rule['columns'] = ['absent']
        self.assertFalse(self.compare(self.a.read_text())['agreement'])
    def test_invalid_tolerance(self):
        for value in [float('nan'), float('inf'), -1, True, '0.01']:
            with self.subTest(value=value):
                self.rule['absolute'] = value
                with self.assertRaises(ValueError): self.compare(self.a.read_text())


if __name__ == '__main__': unittest.main()
