"""Reproduce the two MBTracker examples and a six-voice stereo canon."""
from pathlib import Path
import sys
import copy
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'dev/tools/audio'))
import aysong


def examples():
    for name in ('DEMO.AYS', 'WG.AYS'):
        yield name, (ROOT/'mbtracker/build'/name).read_bytes()
    song = aysong.demo().with_voices(6)
    song.name = 'Echoes'
    for pattern in song.patterns:
        for i in range(3):
            # Second chip answers two rows later, an octave below.
            track = pattern.tracks[i+3]
            track[2:] = copy.deepcopy(pattern.tracks[i][:-2])
            for cell in track:
                if isinstance(cell.note, int) and 12 <= cell.note < 96:
                    cell.note -= 12
    yield 'ECHOES.AYS', aysong.encode(song)


if __name__ == '__main__':
    for name, data in examples():
        path = ROOT/'ays'/name
        if '--check' in sys.argv:
            assert path.read_bytes() == data, name
        else:
            path.write_bytes(data)
