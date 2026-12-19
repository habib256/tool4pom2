"""Install just the shared Apple II kit and WG song sources at a fixed revision."""
from pathlib import Path
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REV = '1f61b49e52881bcd6ae5341ff7495d84c2a922e4'
SOURCE = os.environ.get('POM2GAMES_SOURCE', 'https://github.com/habib256/pom2games.git')
KIT = ROOT / '.sdk' / REV
LINK = ROOT / 'dev'


def prepare():
    if not KIT.is_dir():
        KIT.parent.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=KIT.parent) as tmp:
            repo = Path(tmp) / 'git'
            tree = Path(tmp) / 'sdk'
            tree.mkdir()
            subprocess.run(['git', 'init', '--bare', '-q', repo], check=True)
            git = ['git', '--git-dir', repo]
            subprocess.run(git + ['fetch', '-q', '--depth=1', SOURCE, REV], check=True)
            subprocess.run(git + ['--work-tree', tree, 'checkout', REV, '--', 'dev',
                                  'wargalagaii/tools/pt3.py', 'wargalagaii/tools/sound.py',
                                  'wargalagaii/src/music.s'], cwd=tree, check=True)
            tree.rename(KIT)
    target = KIT / 'dev'
    if LINK.resolve() != target:
        if LINK.is_symlink() and LINK.resolve().is_relative_to(KIT.parent):
            LINK.unlink()
        LINK.symlink_to(target.relative_to(ROOT), target_is_directory=True)


if __name__ == '__main__':
    prepare()
