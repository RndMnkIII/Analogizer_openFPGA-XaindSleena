#!/usr/bin/env python3
"""Analiza el log de tb_ntsc_out.sv: anchos de pulsos de sync, estructura vertical, centrado de la imagen.
uso: analyze_ntsc.py <log> <480i|480p>
"""
import sys
CLK = 48.335664  # MHz
log, mode = sys.argv[1], sys.argv[2]
HALF = 1536
C, S, E, F = [], [], [], []
for l in open(log):
    p = l.split()
    if p[0] == 'C': C.append((int(p[1]), int(p[2])))
    elif p[0] == 'S': S.append((int(p[1]), int(p[2]), int(p[3])))
    elif p[0] == 'E': E.append((int(p[1]), int(p[2]), int(p[3])))
    elif p[0] == 'F': F.append(int(p[1]))
us = lambda n: n / CLK
# pulsos de sync (nivel bajo): (inicio, ancho)
pulses = []
for i in range(len(C) - 1):
    if C[i][1] == 0 and C[i+1][1] == 1:
        pulses.append((C[i][0], C[i+1][0] - C[i][0]))
print(f"{len(pulses)} pulsos de sync, {len(S)} lineas de imagen, {len(F)} marcas de cuadro")
widths = {}
for s, w in pulses: widths[w] = widths.get(w, 0) + 1
print("anchos de pulso (clk: n):", dict(sorted(widths.items())))
for w in sorted(widths): print(f"   {w} clk = {us(w):.2f} us  x{widths[w]}")

# estructura: clasifica pulsos
if mode == '480i':
    HS, EQ, SER = 227, 111, HALF - 227
else:
    HS, VS = 111, HALF - 111
cls = []
for s, w in pulses:
    if mode == '480i': k = 'H' if abs(w-HS) < 4 else ('e' if abs(w-EQ) < 4 else ('S' if abs(w-SER) < 4 else '?'))
    else:              k = 'H' if abs(w-HS) < 4 else ('V' if abs(w-VS) < 4 else '?')
    cls.append((s, w, k))
# distancias entre inicios de pulso, en semilineas
gaps = [round((cls[i+1][0]-cls[i][0]) / HALF, 2) for i in range(len(cls)-1)]
# busca bloques verticales
if mode == '480i':
    idx = [i for i, c in enumerate(cls) if c[2] in 'eS']
else:
    idx = [i for i, c in enumerate(cls) if c[2] == 'V']
# agrupa consecutivos
blocks, cur = [], []
for i in idx:
    if cur and i != cur[-1] + 1: blocks.append(cur); cur = []
    cur.append(i)
if cur: blocks.append(cur)
print(f"bloques verticales: {len(blocks)}")
bstart = []
for b in blocks:
    seq = ''.join(cls[i][2] for i in b)
    bstart.append(cls[b[0]][0])
    print(f"   inicio {cls[b[0]][0]} ({len(b)} pulsos): {seq}")
if len(bstart) > 1:
    print("separacion entre inicios de sincronismo vertical (semilineas de 1536 clk):",
          [round((bstart[i+1]-bstart[i]) / HALF, 3) for i in range(len(bstart)-1)])
    tot = (bstart[-1]-bstart[0]) / HALF / (len(bstart)-1)
    print(f"   media: {tot:.3f} hl/cuadro  -> {2*1e6*CLK/ (tot*HALF*2)/1e6*1e6/1e6:.4f}")
    fr = (bstart[-1]-bstart[0]) / (len(bstart)-1)
    print(f"   periodo medio {fr:.1f} clk = {us(fr)/1000:.4f} ms -> {1e6*CLK/fr:.4f} Hz (campo/cuadro)")

# lineas de imagen: posicion respecto al ultimo pulso H
def last_h_before(t):
    best = None
    for s, w, k in cls:
        if k == 'H' and s <= t: best = s
        if s > t: break
    return best
off_s, off_e = [], []
for (t, r, g), (te, re, ge) in zip(S, E):
    h = last_h_before(t)
    if h is None: continue
    off_s.append(t - h); off_e.append(te - h)
if off_s:
    print(f"imagen: inicio {min(off_s)}..{max(off_s)} clk tras el flanco de hsync ({us(sum(off_s)/len(off_s)):.2f} us), fin {min(off_e)}..{max(off_e)} clk")
    w = [te - t for (t, _, _), (te, _, _) in zip(S, E)]
    print(f"   anchura de imagen {min(w)}..{max(w)} clk = {us(sum(w)/len(w)):.2f} us")
    line = 3072 if mode == '480i' else HALF
    cen = (sum(off_s)/len(off_s) + sum(off_e)/len(off_e))/2
    print(f"   centro de la imagen {us(cen):.2f} us desde el inicio del sync (linea {us(line):.2f} us)")
print("primeros pixels (col,linea):", S[:2], " ultimos:", E[:2])
colmin = min(r for _, r, _ in S); colmax = max(r for _, r, _ in E)
print(f"   col primer pixel {colmin} ; col ultimo pixel {colmax}")

# vertical: lineas de imagen por cuadro y posicion respecto al bloque vertical
if len(blocks) > 2:
    print("--- vertical ---")
    for k in range(len(bstart)-1):
        t0, t1 = bstart[k], bstart[k+1]
        ln = [t for (t, _, _) in S if t0 <= t < t1]
        if ln:
            hl_first = (ln[0]-t0) / HALF
            hl_last  = (ln[-1]-t0) / HALF
            print(f"   cuadro {k}: {len(ln)} lineas de imagen; 1a a {hl_first:.2f} hl del inicio del sync vertical, ultima a {hl_last:.2f} hl, cuadro de {(t1-t0)/HALF:.2f} hl")
