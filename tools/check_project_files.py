#!/usr/bin/env python3
"""Comprueba que todos los ficheros que referencian el .qsf y los .qip/.sip estan en git.
El CI compila desde un checkout limpio: un fichero que solo existe en un equipo local rompe el build.

    python3 tools/check_project_files.py [src/fpga/xaindSleena_pocket.qsf]
Sale con codigo 1 si falta alguno.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QSF = sys.argv[1] if len(sys.argv) > 1 else "src/fpga/xaindSleena_pocket.qsf"
os.chdir(ROOT)
PROJ_DIR = os.path.dirname(QSF)
tracked = set(subprocess.check_output(["git", "ls-files"], text=True).splitlines())
KINDS = ("VERILOG_FILE|SYSTEMVERILOG_FILE|VHDL_FILE|QIP_FILE|SIP_FILE|MIF_FILE|HEX_FILE|SDC_FILE|"
         "TCL_SCRIPT_FILE|QSYS_FILE|IP_FILE|MISC_FILE|SOURCE_FILE|PRE_FLOW_SCRIPT_FILE|POST_FLOW_SCRIPT_FILE")
seen, missing = set(), []


def scan(f):
    f = os.path.normpath(f)
    if f in seen:
        return
    seen.add(f)
    d = os.path.dirname(f)
    for line in open(f, encoding="utf-8", errors="replace"):
        if line.lstrip().startswith("#"):
            continue
        m = re.search(r"-name\s+(" + KINDS + r")\s+(.*)", line)
        if not m:
            continue
        rest = re.sub(r"\s+-(library|entity|hdl_version|section_id|tcl_ver).*", "", m.group(2).strip())
        m2 = re.search(r"\[file join \$::quartus\(qip_path\)\s+([^\]]+)\]", rest)
        p = (m2.group(1) if m2 else rest).strip().strip('"')
        if p.startswith("quartus_sh:"):
            p = p.split(":", 1)[1]
        if not p or "$" in p:
            continue
        # relativo al .qip/.qsf que lo cita, o al directorio del proyecto
        cands = [os.path.normpath(os.path.join(d, p)), os.path.normpath(os.path.join(PROJ_DIR, p))]
        hit = next((c for c in cands if c in tracked), None)
        if hit is None:
            missing.append((f, p))
        elif hit.endswith((".qip", ".sip")):
            scan(hit)


scan(QSF)
print(f"{len(seen)} ficheros de proyecto revisados")
for f, p in missing:
    print(f"::error file={f}::referencia a un fichero que no esta en git: {p}")
sys.exit(1 if missing else 0)
