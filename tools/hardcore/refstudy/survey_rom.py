#!/usr/bin/env python3
"""Survey of a Game Boy Color ROM that is (or may be) a Pokemon Crystal hack. Reads the ROM file only, no emulator.
usage: survey_rom.py ROM [--vanilla "Pokemon - Crystal Version (USA, Europe) (Rev 1).gbc"] [--json out.json]
Prints: header and checksums, bank fill, the species and move name tables (found by their Crystal text encoding), how much of the ROM is
byte identical to vanilla Crystal (per bank, and as shared 16 byte windows), and the longest text runs found.
Everything here is measured; what the numbers mean is written up in research/README.md."""
import argparse
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
VANILLA = os.path.join(ROOT, "Pokemon - Crystal Version (USA, Europe) (Rev 1).gbc")


def enc(s):
    """Crystal text encoding for the characters the name tables use."""
    out = bytearray()
    for ch in s:
        if "A" <= ch <= "Z":
            out.append(0x80 + ord(ch) - 65)
        elif "a" <= ch <= "z":
            out.append(0xA0 + ord(ch) - 97)
        else:
            out.append({" ": 0x7F, "-": 0xE3, ".": 0xE8, "'": 0xE0, "?": 0xE6, "!": 0xE7, "@": 0x50, "0": 0xF6, "1": 0xF7, "2": 0xF8,
                        "3": 0xF9, "4": 0xFA, "5": 0xFB, "6": 0xFC, "7": 0xFD, "8": 0xFE, "9": 0xFF, "&": 0xE9, ":": 0x9C, "(": 0x9A, ")": 0x9B}[ch])
    return bytes(out)


def dec(b):
    out = []
    for x in b:
        if 0x80 <= x <= 0x99:
            out.append(chr(65 + x - 0x80))
        elif 0xA0 <= x <= 0xB9:
            out.append(chr(97 + x - 0xA0))
        elif x == 0x7F:
            out.append(" ")
        elif x == 0xE3:
            out.append("-")
        elif x == 0xE8:
            out.append(".")
        elif x == 0xE0:
            out.append("'")
        elif x == 0xE6:
            out.append("?")
        elif x == 0xE7:
            out.append("!")
        elif x == 0xE9:
            out.append("&")
        elif 0xF6 <= x <= 0xFF:
            out.append(str(x - 0xF6))
        elif x == 0x50:
            return "".join(out), True
        else:
            return "".join(out), False
    return "".join(out), False


def header(d):
    h = {"title": d[0x134:0x144].split(b"\0")[0].decode("latin1"), "cgb_flag": hex(d[0x143]), "cart_type": hex(d[0x147]),
         "rom_size_code": hex(d[0x148]), "ram_size_code": hex(d[0x149]), "version": d[0x14C], "bytes": len(d), "banks": len(d) // 0x4000,
         "sha256": hashlib.sha256(d).hexdigest()}
    x = 0
    for b in d[0x134:0x14D]:
        x = (x - b - 1) & 255
    h["header_checksum_ok"] = x == d[0x14D]
    h["global_checksum_ok"] = ((sum(d) - d[0x14E] - d[0x14F]) & 0xFFFF) == (d[0x14E] << 8 | d[0x14F])
    return h


def bank_fill(d):
    out = []
    for b in range(len(d) // 0x4000):
        chunk = d[b * 0x4000:(b + 1) * 0x4000]
        used = sum(1 for x in chunk if x not in (0x00, 0xFF))
        out.append(round(100.0 * used / 0x4000))
    return out


def fixed_table(d, first, size, limit=1500):
    """Fixed width name table starting at the first name; returns the decoded names."""
    pos = d.find(enc(first))
    if pos < 0:
        return None, []
    names = []
    p = pos
    while len(names) < limit and p + size <= len(d):
        s, term = dec(d[p:p + size])
        if not term or not s:
            break
        names.append(s)
        p += size
    return pos, names


def var_table(d, first, limit=3000):
    pos = d.find(enc(first + "@"))
    if pos < 0:
        return None, []
    names = []
    p = pos
    while len(names) < limit:
        s, term = dec(d[p:p + 20])
        if not term or not s:
            break
        names.append(s)
        p += len(enc(s)) + 1
    return pos, names


def similarity(d, van):
    """Per bank share of identical bytes against the same bank of vanilla, and the share of 16 byte windows that also occur in vanilla."""
    per = []
    for b in range(min(len(d), len(van)) // 0x4000):
        a = d[b * 0x4000:(b + 1) * 0x4000]
        v = van[b * 0x4000:(b + 1) * 0x4000]
        used = [i for i in range(0x4000) if a[i] not in (0, 0xFF)]
        same = sum(1 for i in used if a[i] == v[i])
        per.append(round(100.0 * same / len(used)) if used else None)
    win = set(van[i:i + 16] for i in range(0, len(van) - 16))
    tot = hit = 0
    for i in range(0, len(d) - 16, 4):
        w = d[i:i + 16]
        if w.count(0) > 12 or w.count(255) > 12:
            continue
        tot += 1
        hit += w in win
    return per, round(100.0 * hit / tot, 1) if tot else None


def text_runs(d, minlen=14, top=12):
    runs = []
    for m in re.finditer(rb"[\x80-\x99\xa0-\xb9\x7f\xe3\xe6\xe7\xe8\x9a-\x9f\xf4\xe0]{%d,}" % minlen, d):
        s, _ = dec(m.group())
        if len(set(s)) > 5:
            runs.append((len(s), m.start(), s))
    runs.sort(reverse=True)
    return len(runs), runs[:top]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rom")
    ap.add_argument("--vanilla", default=VANILLA)
    ap.add_argument("--json")
    a = ap.parse_args()
    d = open(a.rom, "rb").read()
    out = {"file": os.path.basename(a.rom), "header": header(d), "bank_fill_percent": bank_fill(d)}
    pos, sp = fixed_table(d, "BULBASAUR", 10)
    out["species_table"] = {"offset": pos, "bank": None if pos is None else pos // 0x4000, "count": len(sp), "first": sp[:3], "last": sp[-12:]}
    pos, mv = var_table(d, "POUND")
    out["move_table"] = {"offset": pos, "bank": None if pos is None else pos // 0x4000, "count": len(mv), "last": mv[-8:]}
    if os.path.exists(a.vanilla):
        van = open(a.vanilla, "rb").read()
        per, win = similarity(d, van)
        out["vs_vanilla"] = {"identical_bytes_per_bank_percent": per, "shared_16_byte_windows_percent": win}
        _, vsp = fixed_table(van, "BULBASAUR", 10)
        out["species_not_in_vanilla"] = [n for n in sp if n not in vsp][:80]
        _, vmv = var_table(van, "POUND")
        out["moves_not_in_vanilla"] = [n for n in mv if n not in vmv][:80]
    n, runs = text_runs(d)
    out["text_runs"] = {"count": n, "longest": [[l, hex(o), s[:110]] for l, o, s in runs]}
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    sys.exit(main())
