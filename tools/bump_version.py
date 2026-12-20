#!/usr/bin/env python3
"""Sube el numero de release del core (version + date_release en core.json).

    python3 tools/bump_version.py patch            # 0.2.1 -> 0.2.2
    python3 tools/bump_version.py minor            # 0.2.1 -> 0.3.0
    python3 tools/bump_version.py major            # 0.2.1 -> 1.0.0
    python3 tools/bump_version.py 0.4.0            # version explicita
    python3 tools/bump_version.py --date-only      # solo actualiza la fecha (el CI lo usa al empaquetar)
    opciones: --date YYYY-MM-DD (por defecto hoy, UTC)  --file ruta/core.json

Despues de subir la version: commit, y `git tag vX.Y.Z && git push origin vX.Y.Z` lanza el release en GitHub Actions.
"""
import argparse
import datetime
import re
import sys
from pathlib import Path

DEFAULT = Path(__file__).resolve().parent.parent / "dist/Cores/RndMnkIII.XaindSleena/core.json"
VER = re.compile(r'("version"\s*:\s*")(\d+)\.(\d+)\.(\d+)(")')
DATE = re.compile(r'("date_release"\s*:\s*")(\d{4}-\d{2}-\d{2})(")')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", nargs="?", help="major | minor | patch | X.Y.Z")
    ap.add_argument("--date-only", action="store_true")
    ap.add_argument("--date", default=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"))
    ap.add_argument("--file", type=Path, default=DEFAULT)
    a = ap.parse_args()
    if not a.what and not a.date_only:
        ap.error("indica major | minor | patch | X.Y.Z, o --date-only")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a.date):
        ap.error("--date debe ser YYYY-MM-DD")

    s = a.file.read_text(encoding="utf-8")
    m = VER.search(s)
    if not m or not DATE.search(s):
        sys.exit(f"error: no encuentro version / date_release en {a.file}")
    cur = tuple(int(x) for x in m.group(2, 3, 4))
    if a.date_only:
        new = cur
    elif a.what == "major":
        new = (cur[0] + 1, 0, 0)
    elif a.what == "minor":
        new = (cur[0], cur[1] + 1, 0)
    elif a.what == "patch":
        new = (cur[0], cur[1], cur[2] + 1)
    elif re.fullmatch(r"\d+\.\d+\.\d+", a.what):
        new = tuple(int(x) for x in a.what.split("."))
    else:
        ap.error("version no valida: " + a.what)
    s = VER.sub(lambda mm: f'{mm.group(1)}{new[0]}.{new[1]}.{new[2]}{mm.group(5)}', s, count=1)
    s = DATE.sub(lambda mm: f'{mm.group(1)}{a.date}{mm.group(3)}', s, count=1)
    a.file.write_text(s, encoding="utf-8")
    print(f"{'.'.join(map(str, cur))} -> {'.'.join(map(str, new))}  ({a.date})  {a.file}")


if __name__ == "__main__":
    main()
