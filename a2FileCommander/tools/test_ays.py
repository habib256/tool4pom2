"""Check the real Viewer overlay's two AY buses against MBTracker's model."""
import ctypes
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from mos6502 import CPU

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent/'dev/tools/audio'))
import aysong
SONGS = sorted((ROOT.parent/'ays').glob('*.AYS'))


class Card(CPU):
    def __init__(self):
        super().__init__()
        self.registers = [bytearray(14), bytearray(14)]
        self.selected = [0, 0]

    def wr(self, address, value):
        super().wr(address, value)
        if address in (0xc200, 0xc280):
            chip = int(address == 0xc280)
            if value == 7:
                self.selected[chip] = self.m[address+1]
            elif value == 6:
                self.registers[chip][self.selected[chip]] = self.m[address+1]


class AYS(unittest.TestCase):
    def test_buses(self):
        self.assertEqual(len(SONGS), 3)
        for cpu in ('6502', '65C02'):
            build = ROOT/'build'/('Viewer-' + cpu)
            labels = {n: int(a,16) for a,n in re.findall(r'al ([0-9A-F]+) \.(\w+)', (build/'ays.lbl').read_text())}
            overlay = (build/'ays.PLG').read_bytes()
            for song in SONGS:
                with self.subTest(cpu=cpu, song=song.name):
                    data = song.read_bytes()
                    player = aysong.Player(data)
                    c = Card()
                    c.m[:] = b'\xa5' * 65536
                    c.m[0x1b00:0x1b00+len(overlay)] = overlay
                    c.m[0x3000:0x3000+len(data)] = data
                    c.call(labels['_mb_hw_start'], 2)
                    c.call(labels['_mb_silence'])
                    c.call(labels['_ays_start'])
                    for tick in range(512):
                        frame = player.tick()
                        c.call(labels['_ays_frame'])
                        for chip in range(player.chips):
                            expected = frame[14*chip:14*chip+14]
                            if expected[-1] == 255:
                                expected.pop()
                            self.assertEqual(list(c.registers[chip][:len(expected)]), expected, (tick,chip))
                        if tick == 50:
                            before = [bytes(r) for r in c.registers]
                            c.call(labels['_mb_silence'])
                            self.assertFalse(any(any(r[8:11]) for r in c.registers))
                            c.call(labels['_ays_resume'])
                            self.assertEqual(c.registers,before)
                    c.call(labels['_mb_hw_stop'])
                    self.assertFalse(any(any(r[8:11]) for r in c.registers))
                    self.assertEqual(c.m[0x3000:0x3000+len(data)],data)
                    self.assertFalse(any(0x3000 <= addr < 0xc000 for addr in c.writes))

    def test_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp)/'validate.so'
            subprocess.run(['cc','-x','c','-shared','-fPIC','-I',str(ROOT/'src/plugins'),
                            '-o',str(lib),'-'], input=b'''#include <string.h>
#include "ays_validate.h"
int valid(const unsigned char *p, unsigned n) {return ays_valid(p,n);}
''',check=True)
            valid = ctypes.CDLL(str(lib)).valid
            valid.argtypes = [ctypes.c_char_p,ctypes.c_uint]
            for song in SONGS:
                d = song.read_bytes()
                self.assertTrue(valid(d,len(d)))
                self.assertFalse(valid(d,19))
                self.assertFalse(valid(d.ljust(4097,b'\0'),4097))
                word = lambda at: int.from_bytes(d[at:at+2],'little')
                block = word(word(14))
                track = word(block)
                ins = word(word(16))
                for pos,value in [(3,2),(4,5),(5,65),(6,0),(8,0),(9,254),(10,16),
                                  (11,0),(13,255),(15,255),(17,255),(word(12),255),
                                  (block+1,255),(track,0x78),(track,0xc0),
                                  (ins,4),(ins+1,0),(ins+2,16)]:
                    bad = d[:pos]+bytes([value])+d[pos+1:]
                    self.assertFalse(valid(bad,len(bad)),(song.name,pos,value))


if __name__ == '__main__':
    unittest.main()
