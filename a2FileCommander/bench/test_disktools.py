"""Run FORMAT on both DiskTools images with temporary media only."""
from format import main

if __name__ == '__main__':
    for cpu in ('65C02', '6502'):
        print(cpu, flush=True)
        if main(cpu):
            raise SystemExit(1)
