"""Exercise both editions on disposable ProDOS volumes and verify persisted bytes."""
from pathlib import Path
from tempfile import TemporaryDirectory
from pom2 import ROOT, Session, Pom2, labels
from run import RET, TAB, ESC, volume
from prodos_check import check
from prodos_read import Image

PAYLOAD = bytes(range(256)) * 9
KEEP = b'Keep this file\r'


def open_panel(s, x, folder=None):
    if s.cursor_row(x) is None:
        s.key(TAB)
    s.key(b'/')
    s.wait(lambda: s.has('[Volumes]'), 'volumes')
    s.select('/WORK', x)
    s.key(RET)
    s.p.stable()
    if folder:
        s.select(folder, x)
        s.key(RET)
        s.p.stable()


def operations(s):
    open_panel(s, 40, 'DST')
    open_panel(s, 0, 'SRC')
    s.select('DATA')
    s.key(b'C')
    s.wait(lambda: s.has('Overwrite/Skip/All/None?'), 'overwrite')
    s.key(b'O')
    s.wait(lambda: s.has('1 file copied'), 'copy')
    s.p.stable()
    s.select('MOVE')
    s.key(b'V')
    s.wait(lambda: s.has('1 file moved'), 'move')
    s.p.stable()
    for name, response in [('KEEP', b'N'), ('DROP', b'Y')]:
        s.select(name)
        s.key(b'D')
        s.wait(lambda: s.has('Delete ' + name + '?'), 'named deletion prompt')
        s.key(response)
        s.p.stable()
    assert s.has('1 item deleted.')


def verify_files(path):
    img = Image(path.read_bytes())
    def entries(key):
        return {e[1:1+(e[0] & 15)].decode(): e for e in img.entries(key)}
    root = entries(2)
    for folder, expected in [('SRC', {'KEEP': KEEP, 'DATA': PAYLOAD}),
                             ('DST', {'MOVE': PAYLOAD[::-1], 'DATA': PAYLOAD})]:
        files = entries(int.from_bytes(root[folder][17:19], 'little'))
        assert {k: img.read(v) for k, v in files.items()} == expected, folder


def readers(s):
    open_panel(s, 0)
    for name, label in [('CODE.MAC', 'ProDOS system'), ('LIST.PT3', 'Applesoft'),
                        ('NOTE.PT3', 'Text'), ('SONG.MCS', 'MCS export'),
                        ('BAD.MCS', 'Text'), ('LETTER.BA3', 'AppleWorks word')]:
        s.select(name)
        s.key(b'!')
        s.wait(lambda: label in s.rows()[22], name + ' -> ' + label, 8)
        print(name, label, flush=True)
        if name == 'SONG.MCS':
            s.p.rq('/speed', {'preset': '1x'})
            s.key(RET)
            s.wait(lambda: s.has('Music Construction Set - SONG.MCS'), 'MCS playback', 30)
            s.key(ESC)
            s.p.rq('/speed', {'preset': 'max'})
            s.wait(lambda: s.has('Type  Aux'), 'return from MCS')
            s.p.stable()
        if name in ('CODE.MAC', 'LIST.PT3', 'NOTE.PT3'):
            s.key(RET)
            expected = {'CODE.MAC': 'DISASM -', 'LIST.PT3': 'A2 FILE CMD RUNS APPLESOFT.',
                        'NOTE.PT3': 'Keep this file'}[name]
            s.wait(lambda: s.has(expected), name + ' reader', 8)
            s.key(ESC)
            s.p.stable()


def exercise(profile, cpu):
    name = profile + '-' + cpu
    print(name, flush=True)
    build = ROOT / 'build' / name
    with TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        stage = tmp / 'work'
        stage.mkdir()
        if profile == 'DiskTools':
            (stage / 'SRC').mkdir()
            (stage / 'DST').mkdir()
            files = {'SRC/DATA.BIN': PAYLOAD, 'SRC/MOVE.BIN': PAYLOAD[::-1],
                     'SRC/KEEP.TXT': KEEP, 'SRC/DROP.TXT': b'bye\r', 'DST/DATA.BIN': KEEP}
        else:
            demo = build / 'vol/DEMO'
            files = {'CODE.MAC#FF2000': b'\x4c\x00\x20',
                     'LIST.PT3#FC0801': (demo / 'PROGRAMS/HELLO#FC0801').read_bytes(),
                     'LETTER.BA3#1A0000': (demo / 'DOCUMENTS/LETTER#1A0000').read_bytes(),
                     'NOTE.PT3#040000': KEEP, 'BAD.MCS#040000': KEEP,
                     'SONG.MCS#040000': (demo / 'MUSIC/DEMO.MCS#040000').read_bytes()}
        for filename, data in files.items():
            (stage / filename).write_bytes(data)
        work = volume(stage, tmp / 'work.hdv', 'WORK', 1600)
        boot = tmp / 'boot.hdv'
        boot.write_bytes((ROOT / 'dist' / ('A2FC-' + name + '.2mg')).read_bytes()[64:])
        before = work.read_bytes(), boot.read_bytes()
        with Pom2(boot, hd2=work, port=6741) as p:
            s = Session(p, labels(build / 'a2fc.lbl')).boot()
            (operations if profile == 'DiskTools' else readers)(s)
        result = check(work.read_bytes())
        assert result.complete and not result.findings, result
        assert boot.read_bytes() == before[1]
        if profile == 'DiskTools':
            verify_files(work)
        else:
            assert work.read_bytes() == before[0]
        print('PASS', name, flush=True)


if __name__ == '__main__':
    for cpu in ('65C02', '6502'):
        for profile in ('DiskTools', 'Viewer'):
            exercise(profile, cpu)
