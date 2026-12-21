"""Part of reference study 2 (docs/REFERENCE_STUDY_2.md). Static renderer for Crystal-format maps in a ROM (grayscale): finds headers and the tileset table by structure, LZ-decompresses tilesets, draws blocks."""
import json, sys
from PIL import Image
from mapscan import parse, off
def lz(rom, a):
    out = bytearray(); p = a
    while True:
        c = rom[p]
        if c == 0xff: break
        cmd = c & 0xe0
        if cmd == 0xe0:
            cmd = (c << 3) & 0xe0; n = ((c & 3) << 8 | rom[p+1]) + 1; p += 2
        else:
            n = (c & 31) + 1; p += 1
        if cmd == 0x00: out += rom[p:p+n]; p += n
        elif cmd == 0x20: out += bytes([rom[p]])*n; p += 1
        elif cmd == 0x40:
            for i in range(n): out.append(rom[p + (i & 1)])
            p += 2
        elif cmd == 0x60: out += bytes(n)
        else:
            b = rom[p]; p += 1
            if b & 0x80: src = len(out) - (b & 0x7f) - 1
            else: src = (b << 8 | rom[p]); p += 1
            if cmd == 0x40*1 and False: pass
            if cmd == 0x80:
                for i in range(n): out.append(out[src+i])
            elif cmd == 0xa0:
                for i in range(n): v = out[src+i]; out.append(int(f"{v:08b}"[::-1], 2))
            else:
                for i in range(n): out.append(out[src-i])
    return bytes(out)
def find_headers(rom, recs):
    nb = len(rom)//0x4000
    want = {}
    for m in recs:
        ptr = 0x4000 + (m["addr"] - m["bank"]*0x4000)
        want[(m["bank"], ptr)] = m
    hdr = {}
    for i in range(0, len(rom)-9):
        b = rom[i]
        if b == 0 or b >= nb: continue
        ptr = rom[i+3] | rom[i+4] << 8
        m = want.get((b, ptr))
        if m and 0 < rom[i+1] < 64 and 0 < rom[i+2] < 10:
            hdr.setdefault(m["addr"], []).append(dict(at=i, tileset=rom[i+1], env=rom[i+2], landmark=rom[i+5], music=rom[i+6], pal=rom[i+7], fish=rom[i+8]))
    return hdr
def valid_ts(rom, i, nb):
    t = rom[i:i+15]
    if len(t) < 15: return False
    for k in (0, 3, 6):
        if not (1 <= t[k] < nb and 0x4000 <= (t[k+1] | t[k+2] << 8) < 0x8000): return False
    if t[11] or t[12]: return False
    pm = t[13] | t[14] << 8
    return 0x4000 <= pm < 0x8000 or pm == 0
def find_tilesets(rom):
    nb = len(rom)//0x4000; best = []
    i = 0
    while i < len(rom)-15:
        if valid_ts(rom, i, nb):
            j = i; n = 0
            while valid_ts(rom, j, nb): n += 1; j += 15
            if n >= 8: best.append((i, n))
            i = j
        else: i += 1
    return best
class Tileset:
    def __init__(s, rom, i):
        t = rom[i:i+15]
        g = off(t[0], t[1] | t[2] << 8); m = off(t[3], t[4] | t[5] << 8); c = off(t[6], t[7] | t[8] << 8)
        s.gfx = lz(rom, g)
        s.meta = rom[m:m+256*16]
def tile_px(gfx, n):
    d = gfx[n*16:n*16+16]
    if len(d) < 16: return [[0]*8 for _ in range(8)]
    return [[((d[2*r] >> (7-c)) & 1) | (((d[2*r+1] >> (7-c)) & 1) << 1) for c in range(8)] for r in range(8)]
SH = [255, 170, 85, 0]
def render(rom, m, ts, tc={}):
    h, w = m["h"], m["w"]; im = Image.new("L", (w*32, h*32), 255); px = im.load()
    blocks = rom[m["blk"]:m["blk"]+h*w]
    def tile(tid):
        if tid in tc: return tc[tid]
        if tid < 0x60: n = tid
        elif 0x80 <= tid < 0xe0: n = 0x60 + tid - 0x80
        else: n = None
        tc[tid] = tile_px(ts.gfx, n) if n is not None else [[0]*8 for _ in range(8)]
        return tc[tid]
    for by in range(h):
        for bx in range(w):
            bl = blocks[by*w+bx]; mt = ts.meta[bl*16:bl*16+16]
            if len(mt) < 16: continue
            for ty in range(4):
                for tx in range(4):
                    t = tile(mt[ty*4+tx])
                    for r in range(8):
                        for c in range(8): px[bx*32+tx*8+c, by*32+ty*8+r] = SH[t[r][c]]
    return im
if __name__ == "__main__":
    rom = open(sys.argv[1], "rb").read()
    recs = list(parse(rom).values()); hdr = find_headers(rom, recs); tsl = find_tilesets(rom)
    print(len(recs), "records", len(hdr), "with headers; tileset tables (offset, count):", [(hex(a), n) for a, n in tsl])
