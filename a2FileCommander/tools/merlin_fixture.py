"""Populate the optional Merlin test cache without replacing existing files."""
import hashlib
import os
from pathlib import Path
import shutil
import tempfile
from urllib.request import urlopen

DISK = 'images/programming/assembler/merlin/MERLIN-8_DOS33.dsk'
URL = 'https://www.apple.asimov.net/' + DISK
SHA256 = '261a903626caa2ca99f1ce0ba147065d78614ef7e1291bf8d055c66eca1f73d9'
SIZE = 35 * 16 * 256


def verify(stream):
    data = stream.read(SIZE + 1)
    if len(data) != SIZE or hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError('Unexpected Merlin DOS 3.3 disk size or SHA-256')
    return data


def prepare():
    path = Path.home() / '.cache/a2fc/asimov_corpus/raw' / DISK
    if not path.exists():
        with urlopen(URL, timeout=30) as response:
            data = verify(response)
        path.parent.mkdir(parents=True, exist_ok=True)
        # Publish only after close, never replace a concurrent download.
        with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
            staged = Path(tmp) / path.name
            staged.write_bytes(data)
            try:
                os.link(staged, path)
            except FileExistsError:
                pass
    with path.open('rb') as cached:
        verify(cached)
    print('Merlin DOS 3.3 verified:', path)


if __name__ == '__main__':
    for tool in ('cl65', 'sim65'):
        if not shutil.which(tool):
            raise SystemExit('Missing cc65 tool: ' + tool)
    prepare()
