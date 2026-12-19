"""Boot temporary copies of each tool4pom2 image in headless POM2."""
from pathlib import Path
from tempfile import TemporaryDirectory
from pom2 import ROOT, Session, Pom2, labels
from run import RET, TAB, ESC
from prodos_check import check

def exercise(profile, cpu):
    name = profile + '-' + cpu
    print(name, flush=True)
    data = (ROOT / 'dist' / ('A2FC-' + name + '.2mg')).read_bytes()
    assert data[:4] == b'2IMG'
    result = check(data[64:])
    assert result.complete and not result.findings
    with TemporaryDirectory() as tmp:
        disk = Path(tmp) / 'boot.hdv'
        disk.write_bytes(data[64:])
        with Pom2(disk, port=6739) as p:
            s = Session(p, labels(ROOT / 'build' / name / 'a2fc.lbl')).boot()
            assert profile in s.rows()[20]
            if profile == 'DiskTools':
                s.key(b'!')
                # POM2 can sample the first line before the rest is drawn.
                def menu_ready():
                    screen = '\n'.join(s.rows())
                    return all(label in screen for label in ('BLKEDIT', 'BLKVIEW', 'Disks, rescue'))
                s.wait(menu_ready, 'disk menu')
                return
            s.select('A2FILE.SYSTEM')
            s.key(RET)
            s.wait(lambda: s.has('DISASM -'), 'SYS inspection')
            s.key(ESC)
            p.stable()
            s.key(TAB)
            s.select('PROGRAMS', 40)
            s.key(RET)
            s.wait(lambda: s.has('HELLO.INT'), 'programs')
            p.stable()
            s.select('HELLO', 40)
            s.key(RET)
            s.wait(lambda: s.has('A2 FILE CMD RUNS APPLESOFT.'), 'BASIC listing')
            p.stable()
            s.key(ESC)
            p.stable()
            s.key(ESC)
            p.stable()
            for folder in ('PICTURES', 'ALBUM'):
                s.select(folder, 40)
                s.key(RET)
                p.stable()
            s.select('TIGER', 40)
            s.key(RET)
            s.wait(lambda: s.value('view', 1) == 1, 'HGR')
            s.key(ESC)
            p.stable()
        assert disk.read_bytes() == data[64:], 'Viewer changed its volume'

if __name__ == '__main__':
    for cpu in ('65C02', '6502'):
        for profile in ('Viewer', 'DiskTools'):
            exercise(profile, cpu)
