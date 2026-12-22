"""Part of the Coral study (docs/CORAL_STUDY.md). Parser for the Pokemon Coral 2022 demo maps.

Coral uses Polished Crystal's map format, not vanilla's:
* map group table at $2E:$4000, 9 byte map headers as in vanilla (attributes bank, tileset, environment, attributes pointer, landmark, music, palette, fishing group)
* 10 byte map attributes: border, height, width, blocks bank and pointer, script header bank and pointer, connection flags (then 12 bytes per connection)
* block data is LZ compressed (vanilla's LZ command set)
* the script header holds scene scripts (2 bytes each), callbacks (3), warps (5), coord events (5), bg events (5) and objects (13), each list led by a count byte
* 18 byte tileset entries at $0C:$624A indexed by tileset number minus one: bank, three graphics pointers, then 3 byte pointers to metatiles, collision and attributes, then an animation pointer
Addresses were found by hooking the running game, the format was confirmed against the Polished Crystal source."""
import os

from maprender import lz

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
ROM_PATH = os.path.join(ROOT, "research/roms/pokemon-coral-2022-demo-v1.2.gbc")
rom = open(ROM_PATH, "rb").read()
MAP_BANK, TS_BANK, TS_ADDR = 0x2E, 0x0C, 0x624A
BEDROOM = (1, 2)  # where a new game starts (wMapGroup $DC2A, wMapNumber $DC2B)


def off(bank, ptr):
    return bank * 0x4000 + ptr - 0x4000 if ptr >= 0x4000 else ptr


def u16(a):
    return rom[a] | rom[a + 1] << 8


def headers():
    base = MAP_BANK * 0x4000
    count = (u16(base) - 0x4000) // 2
    ptrs = [u16(base + 2 * i) for i in range(count)]
    starts = sorted(set(ptrs))
    for group, p in enumerate(ptrs, 1):
        end = next((q for q in starts if q > p), None)
        a, k = off(MAP_BANK, p), 0
        while not (end and p + 9 * k >= end):
            h = rom[a + 9 * k:a + 9 * k + 9]
            ap = h[3] | h[4] << 8
            if not (1 <= h[0] < 0x100 and 0x4000 <= ap < 0x8000 and 0 < h[2] < 10):
                break
            yield dict(g=group, m=k + 1, ab=h[0], ts=h[1], env=h[2], ap=ap)
            k += 1


def attributes(h):
    a = off(h["ab"], h["ap"])
    r = rom[a:a + 10]
    d = dict(border=r[0], h=r[1], w=r[2], bb=r[3], bp=r[4] | r[5] << 8, sb=r[6], sp=r[7] | r[8] << 8, cf=r[9], conns=[])
    p = a + 10
    for bit in (8, 4, 2, 1):  # north, south, west, east
        if d["cf"] & bit:
            d["conns"].append((bit, rom[p + 0], rom[p + 1]))
            p += 12
    return d


def events(h):
    p = off(h["sb"], h["sp"])
    out = {}
    for key, size in (("scenes", 2), ("callbacks", 3), ("warps", 5), ("coords", 5), ("bgs", 5), ("objs", 13)):
        n = rom[p]
        p += 1
        out[key] = [bytes(rom[p + size * i:p + size * (i + 1)]) for i in range(n)]
        out[key + "_at"] = p
        p += size * n
    return out


def blocks(h):
    return lz(rom, off(h["bb"], h["bp"]))[:h["h"] * h["w"]]


def lz_length(a):
    """Compressed size in bytes of the LZ stream at offset a."""
    p = a
    while rom[p] != 0xFF:
        c = rom[p]
        cmd = c & 0xE0
        if cmd == 0xE0:
            cmd = (c << 3) & 0xE0
            n = ((c & 3) << 8 | rom[p + 1]) + 1
            p += 2
        else:
            n = (c & 31) + 1
            p += 1
        if cmd == 0x00:
            p += n
        elif cmd == 0x20:
            p += 1
        elif cmd == 0x40:
            p += 2
        elif cmd != 0x60:
            p += 1 if rom[p] & 0x80 else 2
    return p + 1 - a


def world():
    maps = {}
    for h in headers():
        h.update(attributes(h))
        h["ev"] = events(h)
        maps[(h["g"], h["m"])] = h
    return maps


def reachable(maps, start=BEDROOM):
    """Maps linked to the start by warps and edge connections. This is the map graph, not proof a player can walk there."""
    seen, queue = {start}, [start]
    while queue:
        h = maps[queue.pop(0)]
        links = [(w[3], w[4]) for w in h["ev"]["warps"]] + [(c[1], c[2]) for c in h["conns"]]
        for t in links:
            if t in maps and t not in seen:
                seen.add(t)
                queue.append(t)
    return seen
