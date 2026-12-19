"""Viewer opens MBTracker songs on temporary HDVs, refuses bad tracks."""
from pathlib import Path
from tempfile import TemporaryDirectory
from pom2 import ROOT, Session, Pom2, labels
from run import RET, ESC, volume
from edition_cases import open_panel


def check(cpu):
    build = ROOT / 'build' / ('Viewer-' + cpu)
    reg = labels(build/'ays.lbl')['_ays_regs']
    with TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        stage = tmp/'songs'
        stage.mkdir()
        for song in (ROOT.parent/'ays').glob('*.AYS'):
            (stage/song.name).write_bytes(song.read_bytes())
        demo = (stage/'DEMO.AYS').read_bytes()
        (stage/'BAD.AYS').write_bytes(demo[:24])
        (stage/'LARGE.AYS').write_bytes(demo.ljust(4097, b'\0'))
        (stage/'RENAMED.BIN').write_bytes(demo)
        work = volume(stage, tmp/'work.hdv', 'WORK', 1600)
        boot = tmp/'boot.hdv'
        boot.write_bytes((ROOT/'dist'/('A2FC-Viewer-' + cpu + '.2mg')).read_bytes()[64:])
        before = work.read_bytes(), boot.read_bytes()
        with Pom2(boot, hd2=work, port=6745) as p:
            s = Session(p, labels(build/'a2fc.lbl')).boot()
            open_panel(s, 0)
            for name in ('DEMO.AYS', 'ECHOES.AYS', 'WG.AYS', 'RENAMED', 'BAD.AYS', 'LARGE.AYS'):
                s.select(name)
                s.key(RET)
                if name in ('BAD.AYS', 'LARGE.AYS'):
                    s.wait(lambda: s.has('Invalid AYS'), name, 12)
                else:
                    s.wait(lambda: s.has('MBTracker AYS - ' + name), name, 12)
                    s.wait(lambda: any(p.peek(reg+8,3)), 'nonzero AYS volume', 10)
                    if name == 'ECHOES.AYS':
                        s.wait(lambda: any(p.peek(reg+24,3)), 'second chip', 10)
                        s.key(b'P')
                        paused = p.peek(reg,32)
                        p.stable()
                        assert p.peek(reg,32) == paused
                        s.key(b'P')
                        s.wait(lambda: p.peek(reg,32) != paused, 'resume')
                        s.key(b'R')
                    s.key(ESC)
                    s.wait(lambda: s.has('Type  Aux'), 'return from AYS')
                p.stable()
                print('PASS', cpu, name, flush=True)
        assert before == (work.read_bytes(), boot.read_bytes())


if __name__ == '__main__':
    for cpu in ('65C02', '6502'):
        check(cpu)
