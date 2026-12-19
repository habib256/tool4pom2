"""Every bench belongs to the legacy runner or the root Makefile."""
import re
import sys
import unittest
import os
import tempfile
from unittest.mock import patch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'bench'))
import all as runner                            # bench/all.py, the table
import plugins as overlay_benches               # bench/plugins.py, the overlay list

MAKE = (ROOT.parent / 'Makefile').read_text()
TEST = MAKE.split('test: all test-apps', 1)[1].split('\n\n', 1)[0]
EDITION_BENCHES = set(re.findall(r'python3 bench/(\w+)\.py', TEST))


class Inventory(unittest.TestCase):
    def test_stale_legacy_boot_is_refused(self):
        with tempfile.TemporaryDirectory(prefix='bench-freshness-') as tmp:
            root=Path(tmp)
            (root/'build-6502/legacy').mkdir(parents=True)
            resident=root/'build-6502/A2FILE.CODE.BIN'
            boot=root/'build-6502/legacy/BOOT.po'
            resident.write_bytes(b'new resident');boot.write_bytes(b'old fixture')
            os.utime(resident,(20,20));os.utime(boot,(10,10))
            with patch.object(runner,'ROOT',root):
                self.assertEqual(runner.stale(),[boot])
                os.utime(boot,(30,30))
                self.assertEqual(runner.stale(),[])

    def test_every_bench_is_played(self):
        played = EDITION_BENCHES | {s.bench for s in runner.STEPS} | set(overlay_benches.BENCHES) | set(runner.HELPERS)
        forgotten = sorted(p.stem for p in (ROOT / 'bench').glob('*.py') if p.stem not in played)
        self.assertEqual(forgotten, [], 'benches in no step of bench/all.py: add them, or say in '
                                        'HELPERS what they are instead')

    def test_every_step_names_a_bench(self):
        for step in runner.STEPS:
            with self.subTest(step=step.name):
                self.assertTrue((ROOT / 'bench' / (step.bench + '.py')).exists())
            for tag in step.needs:
                self.assertIn(tag, runner.FIXTURES, step.name)

    def test_step_names_are_unique(self):
        names = [s.name for s in runner.STEPS]
        self.assertEqual(sorted(names), sorted(set(names)))

    def test_the_overlay_list_is_real(self):
        for name in overlay_benches.BENCHES:
            self.assertTrue((ROOT / 'bench' / (name + '.py')).exists(), name)

    def test_helpers_serve_a_bench(self):
        """A helper is imported by a bench, or builds a fixture: never idle."""
        imported = set()
        for path in (ROOT / 'bench').glob('*.py'):
            imported |= set(re.findall(r'^\s*(?:from|import)\s+(\w+)', path.read_text(), re.M))
        builders = {Path(part).stem for fixture in runner.FIXTURES.values()
                    for part in (fixture.build or []) if part.endswith('.py')}
        for name in runner.HELPERS:
            if name in ('all', 'plugins'):      # the runners themselves
                continue
            self.assertTrue(name in imported or name in builders,
                            '%s is neither imported by a bench nor a fixture builder: '
                            'it is probably a bench, so give it a step' % name)

    def test_editions_have_runnable_benches(self):
        self.assertTrue({'ays', 'editions', 'edition_cases', 'edition_images',
                         'test_disktools'} <= EDITION_BENCHES)
        for name in EDITION_BENCHES:
            self.assertTrue((ROOT / 'bench' / (name + '.py')).is_file(), name)

    def test_ports_are_read_from_the_bench(self):
        """The runner never writes a port down: it reads them to avoid collisions."""
        self.assertIn(6601, runner.ports('smoke'))
        self.assertIn(6849, runner.ports('fixit'))


if __name__ == '__main__':
    unittest.main()
