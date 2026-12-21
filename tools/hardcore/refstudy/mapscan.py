"""Part of reference study 2 (docs/REFERENCE_STUDY_2.md). Find Crystal-format map attribute records in a ROM by structure and parse their events.
Record (12 bytes): border, height, width, blocks bank, blocks ptr, script bank, script ptr, events ptr, connection flags.
Events at (script bank : events ptr): 00 00, n warps (5 B), n coord (8 B), n bg (5 B), n objects (13 B)."""
import sys, json
def off(bank, ptr): return bank*0x4000 + (ptr-0x4000) if bank else ptr
def parse(rom):
    nb = len(rom)//0x4000
    out = {}
    for b in range(1, nb):
        base = b*0x4000
        for o in range(0, 0x4000-12):
            a = base+o
            h, w = rom[a+1], rom[a+2]
            if not (2 <= h <= 90 and 2 <= w <= 90): continue
            bb, bp = rom[a+3], rom[a+4] | rom[a+5] << 8
            sb, sp, ep = rom[a+6], rom[a+7] | rom[a+8] << 8, rom[a+9] | rom[a+10] << 8
            cf = rom[a+11]
            if not (1 <= bb < nb and 0x4000 <= bp < 0x8000 and sb == b or sb >= 1): pass
            if not (1 <= bb < nb and 0x4000 <= bp < 0x8000): continue
            if not (1 <= sb < nb and 0x4000 <= sp < 0x8000 and 0x4000 <= ep < 0x8000): continue
            if cf & 0xf0: continue
            e = off(sb, ep)
            if e+2 >= len(rom) or rom[e] or rom[e+1]: continue
            p = e+2
            try:
                nw = rom[p]; p += 1 + 5*nw
                nc = rom[p]; p += 1 + 8*nc
                ng = rom[p]; p += 1 + 5*ng
                no = rom[p]; p += 1 + 13*no
            except IndexError: continue
            if nw > 30 or nc > 30 or ng > 40 or no > 40: continue
            if nw+nc+ng+no == 0: continue
            # sanity: object records have y,x inside the map (+4 border) and plausible sprite ids
            pe = e+2; pe += 1 + 5*nw; pe += 1 + 8*nc; pe += 1 + 5*ng; no_ = rom[pe]; ok = True
            for i in range(no_):
                r = pe+1+13*i
                y, x = rom[r+1]-4, rom[r+2]-4
                if r+3 >= len(rom): ok=False; break
                if rom[r+1] >= 0xf8 or rom[r+2] >= 0xf8: continue
                if not (-8 <= y <= 2*h+8 and -8 <= x <= 2*w+8): ok = False; break
            if not ok: continue
            blocks = rom[off(bb, bp):off(bb, bp)+h*w]
            out[a] = dict(addr=a, bank=b, border=rom[a], h=h, w=w, bb=bb, bp=bp, sb=sb, sp=sp, ep=ep, conn=bin(cf).count("1"), cf=cf,
                          warps=nw, coords=nc, bgs=ng, objs=no, ev=e, blk=off(bb, bp))
    return out
def events(rom, m):
    p = m["ev"]+2
    warps = [tuple(rom[p+1+5*i:p+6+5*i]) for i in range(m["warps"])]; p += 1+5*m["warps"]
    p += 1+8*m["coords"]; p += 1+5*m["bgs"]
    objs = [tuple(rom[p+1+13*i:p+14+13*i]) for i in range(m["objs"])]
    return warps, objs
if __name__ == "__main__":
    path = sys.argv[1]; rom = open(path, "rb").read()
    r = parse(rom); print(path.split("/")[-1], len(r), "records")
    json.dump(list(r.values()), open(sys.argv[2], "w"))
