"""Reads the box storage (engine/pc/storage.asm) out of a running emulator."""

NUM_BOXES, PER_BOX, META_LEN, DB_LEN = 14, 20, 33, 55


def text(bytes_):
    out = []
    for b in bytes_:
        if b == 0x50:
            break
        if 0x80 <= b <= 0x99:
            out.append(chr(ord("A") + b - 0x80))
        elif 0xA0 <= b <= 0xB9:
            out.append(chr(ord("a") + b - 0xA0))
        elif b >= 0xF6:
            out.append(chr(ord("0") + b - 0xF6))
        elif b == 0x7F:
            out.append(" ")
        else:
            out.append("?")
    return "".join(out)


def sram(t, name, off, n):
    bank, addr = t.sym[name]
    return [t.pb.memory[bank, addr + off + i] for i in range(n)]


def boxes(t, saved=False):
    """{(box, slot): dict} of every filled slot, from the live or the saved copy."""
    first = "sSavedBoxMeta1" if saved else "sBoxMeta1"
    out = {}
    for b in range(NUM_BOXES):
        meta = sram(t, first, b * META_LEN, META_LEN)
        for s in range(PER_BOX):
            entry = meta[s]
            if not entry:
                continue
            db = "sDBMons2" if meta[PER_BOX + s // 8] >> (s % 8) & 1 else "sDBMons1"
            e = sram(t, db, (entry - 1) * DB_LEN, DB_LEN)
            out[(b + 1, s + 1)] = dict(
                db=db, entry=entry, species=e[0], item=e[1], moves=e[2:6], dvs=e[21:23], pp=e[23:27], level=e[31],
                list_species=e[32], name=text(e[33:44]), ot=text(e[44:55]), raw=e,
            )
    return out


def names(t):
    return [text(sram(t, "sBoxMeta1", b * META_LEN + 23, 9)) for b in range(NUM_BOXES)]
