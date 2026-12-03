"""Calls single routines of the ROM in the emulator, with the other routines they call replaced by stubs.  No hooks (they are fragile): a stub is written
into the ROM image the emulator holds as `jp <snippet in wram>`; the snippet counts the call, stores the register pair it records and returns.

    s = Sim(rom)
    s.stub("StdBattleTextbox")              # returns at once
    s.record("SubtractHPFromUser", "bc")    # s.calls("SubtractHPFromUser") -> number of calls, s.last("SubtractHPFromUser") -> last bc as a 16 bit number
    s.call("ResidualDamage")                # runs it; registers are set with s.regs(a=.., b=.., hl=..) before
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbtest import T  # noqa: E402

CODE = 0xC000   # the caller: di; ld a, bank; ld [$2000], a; call fn; jr $
SNIP = 0xC100   # stubs, 16 bytes each
VARS = 0xC3F0   # per recorded stub: count, hi, lo (3 bytes, stride 4)
HI, LO = {"a": (None, None), "bc": (0x78, 0x79), "de": (0x7A, 0x7B), "hl": (0x7C, 0x7D)}, None


class Sim:
    def __init__(self, rom):
        self.t = T(rom)
        self.t.tick(120)
        self.pb = self.t.pb
        self.n_rec = 0
        self.rec = {}
        # park the CPU: a halted CPU does not leave HALT when its PC is set.  The VBlank vector is replaced by `jp CODE` and CODE holds `jr $`: at the next
        # VBlank interrupt the CPU wakes, jumps there (IME is cleared by the interrupt) and stays; all later calls just set PC.
        for i, b in enumerate([0x18, 0xFE]):
            self.pb.memory[CODE + i] = b
        for i, b in enumerate([0xC3, CODE & 0xFF, CODE >> 8]):
            self.pb.memory[0, 0x40 + i] = b
        for _ in range(60):
            self.pb.tick(1, False)
            if self.pb.register_file.PC in (CODE, CODE + 1):
                break
        else:
            raise RuntimeError("could not park the CPU")
        self.pb.memory[0xFFFF] = 0
        self.pb.memory[0xFF0F] = 0

    # --- memory
    def sym(self, name):
        return self.t.sym[name]

    def poke(self, name, val, off=0):
        self.t.poke(name, val, off)

    def poke16(self, name, val, off=0):  # big endian, as the HP and stat words are stored
        self.t.poke(name, val >> 8, off)
        self.t.poke(name, val & 0xFF, off + 1)

    def peek(self, name, off=0, n=1):
        return self.t.mem(name, off, n)

    def peek16(self, name, off=0):
        return self.peek(name, off) * 256 + self.peek(name, off + 1)

    def _rom(self, name, data):
        bank, addr = self.sym(name)
        for i, b in enumerate(data):
            self.pb.memory[0 if addr < 0x4000 else bank, addr + i] = b

    # --- stubs
    def stub(self, name):
        self._rom(name, [0xC9])

    def record(self, name, reg="bc"):
        slot = VARS + 4 * self.n_rec
        base = SNIP + 16 * self.n_rec
        self.n_rec += 1
        self.rec[name] = slot
        for i in range(3):
            self.pb.memory[slot + i] = 0
        c, h, l = slot, slot + 1, slot + 2
        code = [0xFA, c & 0xFF, c >> 8, 0x3C, 0xEA, c & 0xFF, c >> 8]  # ld a,[cnt]; inc a; ld [cnt],a
        if reg == "a":
            code += [0xEA, l & 0xFF, l >> 8]
        else:
            hi, lo = {"bc": (0x78, 0x79), "de": (0x7A, 0x7B), "hl": (0x7C, 0x7D)}[reg]
            code += [hi, 0xEA, h & 0xFF, h >> 8, lo, 0xEA, l & 0xFF, l >> 8]
        code += [0xC9]
        for i, b in enumerate(code):
            self.pb.memory[base + i] = b
        self._rom(name, [0xC3, base & 0xFF, base >> 8])

    def calls(self, name):
        return self.pb.memory[self.rec[name]]

    def last(self, name):
        s = self.rec[name]
        return self.pb.memory[s + 1] * 256 + self.pb.memory[s + 2]

    def reset_records(self):
        for s in self.rec.values():
            for i in range(3):
                self.pb.memory[s + i] = 0

    # --- calling
    def call(self, name, a=0, bc=0, de=0, hl=0, max_frames=400):
        bank, addr = self.sym(name)
        code = [0xF3, 0x3E, 0x01, 0xE0, 0x70]  # di; ld a, 1; ldh [rSVBK], a (the game may have another WRAM bank mapped when the CPU was parked)
        if addr >= 0x4000:
            # ld a, bank; ldh [hROMBank], a (farcalls restore the bank from it); ld [$2000], a
            code += [0x3E, bank, 0xE0, self.t.sym["hROMBank"][1] & 0xFF, 0xEA, 0x00, 0x20]
        code += [0x3E, a & 0xFF, 0xCD, addr & 0xFF, addr >> 8, 0x18, 0xFE]  # ld a, <a>; call fn; jr $
        for i, b in enumerate(code):
            self.pb.memory[CODE + i] = b
        end = CODE + len(code) - 2  # the `jr $`
        rf = self.pb.register_file
        rf.B, rf.C = bc >> 8, bc & 0xFF
        rf.D, rf.E = de >> 8, de & 0xFF
        rf.HL = hl
        rf.PC = CODE
        rf.SP = 0xDFF0
        for _ in range(max_frames):
            self.pb.tick(1, False)
            if self.pb.register_file.PC in (end, end + 1):
                break
        else:
            raise RuntimeError(f"{name} did not return")
        return self.pb.register_file
