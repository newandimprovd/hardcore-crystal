"""Original title screen graphics for Hardcore Crystal (replaces the vanilla Pokemon logo, copyright line and the running Suicune).

gfx/title/logo.png   160x64, 2bpp.  Layout is fixed by engine/movie/title.asm and the palette rows in gfx/title/title.pal:
                     y 0-47  big letters (index 2 = letter fill, index 3 = outline, index 1 = shadow; the row gradient comes from the palette)
                     y 48-55 the plate under the logo, tile columns 5-15 (index 3 = plate, index 1 = text)
                     y 56-63 the line at the bottom, tile columns 0-12 (index 2 = text)
gfx/title/suicune.png 128x128: four 64x48 frames of the running figure at (0,0) (64,0) (0,64) (64,64); index 3 = silhouette, index 1 = eyes.
In the PNGs the index is stored as 255 (0), 170 (1), 85 (2), 0 (3).
"""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
GFX = os.path.normpath(os.path.join(HERE, "..", "..", "..", "gfx", "title"))
VAL = {0: 255, 1: 170, 2: 85, 3: 0}

FONT = {
 "A": ".###.|#...#|#...#|#####|#...#|#...#|#...#", "C": ".###.|#...#|#....|#....|#....|#...#|.###.",
 "D": "####.|#...#|#...#|#...#|#...#|#...#|####.", "E": "#####|#....|#....|####.|#....|#....|#####",
 "H": "#...#|#...#|#...#|#####|#...#|#...#|#...#", "I": "#####|..#..|..#..|..#..|..#..|..#..|#####",
 "L": "#....|#....|#....|#....|#....|#....|#####", "M": "#...#|##.##|#.#.#|#.#.#|#...#|#...#|#...#",
 "N": "#...#|##..#|#.#.#|#..##|#...#|#...#|#...#", "O": ".###.|#...#|#...#|#...#|#...#|#...#|.###.",
 "R": "####.|#...#|#...#|####.|#.#..|#..#.|#...#", "S": ".####|#....|#....|.###.|....#|....#|####.",
 "T": "#####|..#..|..#..|..#..|..#..|..#..|..#..", "U": "#...#|#...#|#...#|#...#|#...#|#...#|.###.",
 "W": "#...#|#...#|#...#|#.#.#|#.#.#|##.##|#...#", "Y": "#...#|#...#|.#.#.|..#..|..#..|..#..|..#..",
}

def glyph(ch):
    return [[c == "#" for c in row] for row in FONT[ch].split("|")]

def stamp(img, ch, x, y, scale, val):
    for gy, row in enumerate(glyph(ch)):
        for gx, on in enumerate(row):
            if on:
                for sy in range(scale):
                    for sx in range(scale):
                        img[y + gy * scale + sy][x + gx * scale + sx] = val

def text_width(s, scale, gap):
    return len(s) * (5 * scale + gap) - gap

def draw_text(img, s, x, y, scale, gap, val):
    for ch in s:
        if ch != " ":
            stamp(img, ch, x, y, scale, val)
        x += 5 * scale + gap

def big_line(grid, s, x0, y0):
    """Block letters: shadow (index 1) one pixel down and right, outline (index 3) around the fill (index 2)."""
    W, H = len(grid[0]), len(grid)
    fill = [[0] * W for _ in range(H)]
    x = x0
    for ch in s:
        stamp(fill, ch, x, y0, 3, 1)
        x += 18
    for y in range(H):
        for xx in range(W):
            if fill[y][xx]:
                continue
            near = any(0 <= y + dy < H and 0 <= xx + dx < W and fill[y + dy][xx + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1))
            if near:
                grid[y][xx] = 3
    for y in range(H):
        for xx in range(W):
            if fill[y][xx]:
                grid[y][xx] = 2
    # shadow: a pixel below and right of an outlined or filled pixel, only where still empty
    for y in range(H - 1, 0, -1):
        for xx in range(W - 1, 0, -1):
            if grid[y][xx] == 0 and grid[y - 1][xx - 1] in (2, 3) and grid[y - 1][xx] != 0 or (grid[y][xx] == 0 and grid[y - 1][xx - 1] == 3):
                grid[y][xx] = 1

def make_logo():
    g = [[0] * 160 for _ in range(64)]
    top = [[0] * 160 for _ in range(48)]
    big_line(top, "HARDCORE", 9, 2)
    mid = [[0] * 160 for _ in range(48)]
    big_line(mid, "CRYSTAL", 18, 26)
    for y in range(48):
        for x in range(160):
            g[y][x] = mid[y][x] if mid[y][x] and (y >= 24 or not top[y][x]) else top[y][x]
    # the second line may overlap the outline of the first by a row: keep the first line's fill on top
    for y in range(48):
        for x in range(160):
            if top[y][x] == 2:
                g[y][x] = 2
    # plate, tile columns 5-15
    for y in range(48, 56):
        for x in range(40, 128):
            g[y][x] = 3
    t = "ADULTS ONLY"
    draw_text(g, t, 40 + (88 - text_width(t, 1, 1)) // 2, 48, 1, 1, 1)
    t = "MADE WITH CLAUDE"
    draw_text_idx = [[0] * 160 for _ in range(64)]
    draw_text(draw_text_idx, t, 4, 57, 1, 1, 2)
    for y in range(56, 64):
        for x in range(104):
            if draw_text_idx[y][x]:
                g[y][x] = 2
    im = Image.new("L", (160, 64), 255)
    px = im.load()
    for y in range(64):
        for x in range(160):
            px[x, y] = VAL[g[y][x]]
    return im

# joints of the running figure per frame: head, shoulder, hip, then (knee, foot) of both legs and (elbow, hand) of both arms; facing left
FRAMES = [
 dict(dy=0, leg=[((28, 35), (20, 44)), ((46, 34), (55, 38))], arm=[((24, 21), (19, 14)), ((38, 22), (46, 27))], tail=[(40, 26), (62, 22), (58, 34), (44, 33)]),
 dict(dy=2, leg=[((35, 37), (33, 45)), ((30, 34), (40, 38))], arm=[((29, 24), (24, 20)), ((41, 21), (48, 18))], tail=[(40, 28), (63, 30), (58, 38), (44, 35)]),
 dict(dy=0, leg=[((46, 34), (55, 38)), ((28, 35), (20, 44))], arm=[((38, 22), (46, 27)), ((24, 21), (19, 14))], tail=[(40, 26), (62, 30), (57, 40), (44, 33)]),
 dict(dy=2, leg=[((30, 34), (40, 38)), ((35, 37), (33, 45))], arm=[((41, 21), (48, 18)), ((29, 24), (24, 20))], tail=[(40, 28), (63, 24), (58, 33), (44, 35)]),
]

def frame_image(f):
    im = Image.new("L", (64, 48), 255)
    d = ImageDraw.Draw(im)
    dy = f["dy"]
    def P(p): return (p[0], p[1] + dy)
    hip, sh = P((38, 27)), P((31, 14))
    # far limbs first (same colour, the silhouette does not need depth)
    for (knee, foot) in f["leg"]:
        d.line([hip, P(knee), P(foot)], fill=0, width=5)
        fx, fy = P(foot)
        d.polygon([(fx - 4, fy - 2), (fx + 3, fy - 2), (fx + 3, fy + 1), (fx - 4, fy + 1)], fill=0)
    d.polygon([sh, (hip[0] + 4, hip[1]), (hip[0] - 4, hip[1] + 2), (sh[0] - 5, sh[1] + 4)], fill=0)       # torso leaning forward
    d.polygon([(hip[0] + 4, hip[1] - 4)] + [P(p) for p in f["tail"]], fill=0)                               # coat tails streaming back
    for (elbow, hand) in f["arm"]:
        d.line([sh, P(elbow), P(hand)], fill=0, width=4)
    d.ellipse([sh[0] - 9, sh[1] - 13, sh[0] + 1, sh[1] - 2], fill=0)                                        # hood
    d.polygon([(sh[0] - 1, sh[1] - 12), (sh[0] + 12, sh[1] - 6), (sh[0] + 4, sh[1] - 1)], fill=0)           # hood trailing back
    ex, ey = sh[0] - 7, sh[1] - 8
    d.rectangle([ex, ey, ex + 1, ey], fill=170)                                                              # two red eyes
    d.rectangle([ex + 3, ey, ex + 4, ey], fill=170)
    return im

def make_runner():
    sheet = Image.new("L", (128, 128), 255)
    for i, f in enumerate(FRAMES):
        sheet.paste(frame_image(f), ((i % 2) * 64, (i // 2) * 64))
    return sheet

if __name__ == "__main__":
    make_logo().save(os.path.join(GFX, "logo.png"))
    make_runner().save(os.path.join(GFX, "suicune.png"))
    print("wrote", GFX)
