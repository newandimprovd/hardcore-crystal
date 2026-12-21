#!/usr/bin/env python3
"""Finds the home bank (bank 0) routines of this project's engine inside another Crystal-lineage ROM, so a hack that has no symbol file gets anchors.
usage: locate_routines.py TARGET_ROM [--sym pokecrystal11.sym] [--rom pokecrystal11.gbc] [--json out.json] [--min 20] [--max 48]
For every bank 0 label of the symbol file that is at least --min bytes long, takes up to --max bytes at instruction boundaries from our ROM, blanks the two
operand bytes of absolute address instructions (call, jp, ld to or from [nn], ld rr,nn), and looks for the pattern in the target's bank 0.
A unique hit is reported as label -> offset. Hits mean the routine is unchanged apart from where it points; misses mean it was changed, moved to
another bank or never existed. The share of hits is a measure of how much of the engine core a hack still shares with ours."""
import argparse
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
ABS3 = {0x01, 0x11, 0x21, 0x31, 0x08, 0xC2, 0xC3, 0xC4, 0xCA, 0xCC, 0xCD, 0xD2, 0xD4, 0xDA, 0xDC, 0xEA, 0xFA}
IMM2 = {0x06, 0x0E, 0x16, 0x1E, 0x26, 0x2E, 0x36, 0x3E, 0x10, 0x18, 0x20, 0x28, 0x30, 0x38, 0xC6, 0xCE, 0xD6, 0xDE, 0xE6, 0xEE, 0xF6, 0xFE, 0xE0, 0xF0, 0xE8, 0xF8}


def length(op):
    if op == 0xCB:
        return 2
    if op in ABS3:
        return 3
    if op in IMM2:
        return 2
    return 1


def pattern(rom, start, size, maxlen):
    out = bytearray()
    mask = bytearray()
    i = start
    end = start + size
    while i < end and len(out) < maxlen:
        op = rom[i]
        n = length(op)
        if i + n > end:
            break
        out.append(op)
        mask.append(1)
        if n == 3 and op in ABS3:
            out += b"\x00\x00"
            mask += b"\x00\x00"
        else:
            out += rom[i + 1:i + n]
            mask += b"\x01" * (n - 1)
        i += n
    return bytes(out), bytes(mask)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--sym", default=os.path.join(ROOT, "pokecrystal11.sym"))
    ap.add_argument("--rom", default=os.path.join(ROOT, "pokecrystal11.gbc"))
    ap.add_argument("--json")
    ap.add_argument("--min", type=int, default=20)
    ap.add_argument("--max", type=int, default=48)
    a = ap.parse_args()
    ours = open(a.rom, "rb").read()
    tgt = open(a.target, "rb").read()[:0x4000]
    labels = []
    for line in open(a.sym):
        m = re.match(r"00:([0-9a-fA-F]{4}) ([A-Za-z_][\w.:]*)$", line.strip())
        if m and ":" not in m[2] and "." not in m[2]:
            labels.append((int(m[1], 16), m[2]))
    labels = sorted(set(labels))
    found = {}
    tried = 0
    for k, (addr, name) in enumerate(labels):
        nxt = labels[k + 1][0] if k + 1 < len(labels) else 0x4000
        size = nxt - addr
        if size < a.min or addr < 0x150:
            continue
        pat, mask = pattern(ours, addr, size, a.max)
        if len(pat) < a.min:
            continue
        rx = b"".join(re.escape(bytes([p])) if m else b"." for p, m in zip(pat, mask))
        tried += 1
        hits = [h.start() for h in re.finditer(b"(?s)" + rx, tgt)]
        if len(hits) == 1:
            found[name] = hits[0]
    out = {"target": os.path.basename(a.target), "routines_tried": tried, "unique_hits": len(found),
           "share_percent": round(100.0 * len(found) / tried, 1) if tried else None, "hits": found}
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1, sort_keys=True)
    print(json.dumps({k: v for k, v in out.items() if k != "hits"}, indent=1))
    for n in sorted(found, key=found.get)[:12]:
        print("  %04x %s" % (found[n], n))


if __name__ == "__main__":
    sys.exit(main())
