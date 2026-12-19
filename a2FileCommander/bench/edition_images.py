"""Disk suffixes and DOS Return in the two published profiles, disposable HDVs."""
from pathlib import Path
from tempfile import TemporaryDirectory
from pom2 import ROOT, Session, Pom2, labels
from run import RET, ESC, volume
from edition_cases import open_panel
import mkdos33


def exercise(profile, cpu):
    name = profile + '-' + cpu
    print(name, flush=True)
    with TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        stage = tmp / 'work'
        stage.mkdir()
        (stage / 'A.DSK#060000').write_bytes(mkdos33.build([
            ('GREETINGS', 0, b'HELLO DOS\r\x00')]))
        (stage / 'B.PO#040000').write_bytes(b'This is ProDOS text\r'.ljust(512, b' '))
        tiny = tmp / 'tiny'
        tiny.mkdir()
        (tiny / 'INSIDE.TXT').write_bytes(b'inside\r')
        volume(tiny, stage / 'C.HDV#060000', 'INNER', 64)
        work = volume(stage, tmp / 'work.hdv', 'WORK', 1600)
        boot = tmp / 'boot.hdv'
        boot.write_bytes((ROOT / 'dist' / ('A2FC-' + name + '.2mg')).read_bytes()[64:])
        before = work.read_bytes(), boot.read_bytes()
        with Pom2(boot, hd2=work, port=6743) as p:
            s = Session(p, labels(ROOT / 'build' / name / 'a2fc.lbl')).boot()
            open_panel(s, 0)

            def enter(file, marker):
                s.select(file)
                s.key(RET)
                s.wait(lambda: s.has(marker), file + ' -> ' + marker, 7)
                p.stable()

            def back():
                s.key(ESC)
                p.stable()

            if profile == 'Viewer':
                enter('B.PO', 'This is ProDOS text')
                back()
            enter('A.DSK', 'GREETINGS')
            enter('GREETINGS', 'HELLO DOS')
            back()
            s.key(b'H')
            s.wait(lambda: s.has('Direct DOS hex'), 'forced DOS hex', 8)
            back()
            s.key(b'T')
            s.wait(lambda: s.has('HELLO DOS'), 'forced DOS text', 8)
            back()
            back()
            enter('C.HDV', 'INSIDE')
            back()
        assert (work.read_bytes(), boot.read_bytes()) == before
        print('PASS', name, flush=True)


if __name__ == '__main__':
    for cpu in ('65C02', '6502'):
        for profile in ('DiskTools', 'Viewer'):
            exercise(profile, cpu)
