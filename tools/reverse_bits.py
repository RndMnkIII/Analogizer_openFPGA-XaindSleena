#!/usr/bin/env python3
"""Convierte un .rbf de Quartus en el .rbf_r que carga la Analogue Pocket (cada byte con los bits invertidos).
Equivale a tools/reverse_bits.exe pero es portable (Linux / macOS / Windows / CI).

    python3 tools/reverse_bits.py src/fpga/output_files/xaindSleena_pocket.rbf dist/Cores/RndMnkIII.XaindSleena/xain.rbf_r
"""
import sys

TABLE = bytes(int(f"{i:08b}"[::-1], 2) for i in range(256))


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    src, dst = argv[1], argv[2]
    data = open(src, "rb").read()
    if not data:
        print(f"error: {src} esta vacio", file=sys.stderr)
        return 1
    open(dst, "wb").write(data.translate(TABLE))
    print(f"{src} ({len(data)} bytes) -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
