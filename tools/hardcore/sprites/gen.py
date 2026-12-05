"""Generated creature sprites: renders a recipe (recipes.py) into front.png (base frame plus three animation frames, stacked) and back.png.

build(slug, out_dir) is the module interface used by gen_roster.gen_art.  `python3 gen.py sheet NAME...` writes a contact sheet to
/home/claude/scratch/spr/sheet.png; `python3 gen.py stats` prints the animation tile budget of every recipe.
"""
import json
import os
import shutil
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import faces  # noqa: E402
import handart  # noqa: E402
import menace  # noqa: E402
import importer  # noqa: E402
import plans  # noqa: E402
import rig  # noqa: E402
from recipes import RECIPES  # noqa: E402
from sdf import Model  # noqa: E402

BUDGET = 49  # distinct changed tiles allowed over the three animation frames (the pic animation shares unchanged tiles)
POSES = [{"jaw": 1, "glow": 1, "wing": 0.6}, {"head_dy": 0.06, "breath": 1, "tail": 0.25, "wing": -0.6}, {"head_dy": -0.05, "jaw": 1, "arm": 0.5, "tail": -0.25, "wing": 0.3}]


def c5(c):
    return tuple(round(v * 255 / 31) for v in c)


def _lum(c):
    return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]


_line = None


def _lines():
    global _line
    if _line is None:
        roster = json.load(open(os.path.join(ROOT, "tools/hardcore/roster/roster_out.json")))
        _line = {}
        for x in roster:
            _line.setdefault(x["line"], []).append(x)
        for v in _line.values():
            v.sort(key=lambda m: m["stage"])
    return _line


def lineage(name):
    """Colours of the line (alpha 3.4): a line keeps its main colours from stage to stage, as Game Freak's lines do (Charmander, Charmeleon and
    Charizard share one orange).  A new form takes the two colours of the last vanilla form before it, in 5 bit RGB, the normal pair and the shiny
    pair.  The fourth stage is the same pair a little darker, which is how the menace shows.  None for species that keep their own recipe colours
    (the imported and the hand drawn ones)."""
    rec = RECIPES.get(name)
    if not name or rec is None or rec.get("import_front"):
        return None
    mem = None
    for ln in _lines().values():
        if any(m["const"] == name for m in ln):
            mem = ln
    if mem is None:
        return None
    me = next(m for m in mem if m["const"] == name)
    parent = [m for m in mem if not m["new"] and m["stage"] < me["stage"]]
    if not parent:
        return None
    d = os.path.join(ROOT, "gfx", "pokemon", parent[-1]["const"].lower())
    from PIL import Image
    im = Image.open(os.path.join(d, "front.png"))
    pal = im.getpalette()
    body, accent = [round(v * 31 / 255) for v in pal[3:6]], [round(v * 31 / 255) for v in pal[6:9]]
    if _lum(accent) > _lum(body):
        body, accent = accent, body
    sh = []
    for ln in open(os.path.join(d, "shiny.pal")):
        v = ln.replace("RGB", "").replace(",", " ").split()
        if len(v) == 3:
            sh.append([int(x) for x in v])
    sh = sh[:2] if len(sh) >= 2 else [body, accent]
    if _lum(sh[1]) > _lum(sh[0]):
        sh = [sh[1], sh[0]]
    k = 0.92 if me["stage"] == 4 else 1.0

    def dark(c, f):
        return tuple(max(0, min(31, round(v * f))) for v in c)
    return dict(pal=(dark(body, k), dark(accent, k * 0.94)), shiny=(dark(sh[0], k), dark(sh[1], k * 0.94)))


def palette(rec, shiny=False, name=None):
    lin = lineage(name) if name else None
    a, b = (lin or rec)["shiny" if shiny else "pal"]
    return [(255, 255, 255), c5(a), c5(b), (0, 0, 0)]


def write_shiny(name, out_dir):
    lin = lineage(name)
    if lin:
        with open(os.path.join(out_dir, "shiny.pal"), "w") as f:
            for c in lin["shiny"]:
                f.write("\tRGB %02d, %02d, %02d\n" % tuple(c))


SIZES_FILE = os.path.join(HERE, "sizes.json")
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))


def load_sizes():
    try:
        return json.load(open(SIZES_FILE))
    except (OSError, ValueError):
        return {}


def make_rig(rec, name=None, bulk=None):
    params = faces.posture(rec["plan"], rec["params"], name)
    if bulk is None:
        bulk = load_sizes().get(name, {}).get("bulk", 1.0)  # plumpness from ladder.py bulk: radii scaled, lengths kept

    def builder(pose):
        M = Model()
        M.bulk = bulk
        plans.PLANS[rec["plan"]](M, pose, params)
        if rec.get("ramps"):
            M.ramps = dict(rec["ramps"])
        faces.apply(M, name)
        return M
    f, b = rec["front"], rec["back"]
    views = {k: dict(v) for k, v in rig.VIEWS.items()}
    if name in faces.VIEW and "yaw" not in f and "pitch" not in f:
        f = dict(f, yaw=faces.VIEW[name][0], pitch=faces.VIEW[name][1])
    for k, ov in (("front", f), ("back", b)):
        views[k].update({kk: vv for kk, vv in ov.items() if kk in ("yaw", "pitch", "dist")})
    scale = load_sizes().get(name, {}).get("scale", 1.0)  # the size ladder (ladder.py) shrinks a form that leaves too little room for the next stage
    return rig.Rig(builder, views=views, fill=faces.fill_for(rec["fill"], name) * scale)


def tiles_of(img):
    n = img.shape[0] // 8
    return [img[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] for ty in range(n) for tx in range(n)]


def changed_tiles(base, fr):
    tb, tf = tiles_of(base), tiles_of(fr)
    return [i for i in range(len(tb)) if not np.array_equal(tb[i], tf[i])]


def enforce_budget(frames):
    """Revert tiles of the animation frames to the base until the number of distinct changed tiles fits the budget."""
    base = frames[0]
    out = [base]
    pool = {}
    n = base.shape[0] // 8
    for fr in frames[1:]:
        fr = fr.copy()
        for i in changed_tiles(base, fr):
            ty, tx = divmod(i, n)
            t = fr[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
            key = t.tobytes()
            if key not in pool and len(pool) >= BUDGET:
                fr[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] = base[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
            else:
                pool[key] = True
        out.append(fr)
    return out, len(pool)


REF = "/home/claude/pret_ref"


def derived_parent(name):
    """The vanilla form a new form is grown from (alpha 3.4), or None.  A new stage 4 whose line has a vanilla stage 3 is that picture at its full size with
    the menace pass on it (menace.py), because the vanilla art is more polished than anything the 3D rig draws and a line that keeps its design is what
    evolution looks like.  (Growing a stage 3 from a vanilla stage 2 the same way was tried and gives a picture that is nearly the stage 2 again.)  The
    imported pictures keep their own art."""
    rec = RECIPES.get(name)
    if rec is None or rec.get("import_front") or DERIVE_OFF.get(name):
        return None
    for ln in _lines().values():
        me = next((m for m in ln if m["const"] == name), None)
        if me is None or not me["new"]:
            continue
        before = [m for m in ln if m["stage"] == me["stage"] - 1]
        if me["stage"] == 4 and before and not before[0]["new"]:
            return before[0]["const"]
    return None


DERIVE_OFF = {}  # species that keep their rendered picture although their line has a vanilla form before them
MENACE = {3: dict(step=6, size=3, spur_rows=()), 4: dict(step=5, size=4, spur_rows=(0.45, 0.62))}


def render_derived(parent, name=None, scaled=True):
    """(frames, back, used) of a form grown from vanilla `parent`: all frames of the picture and its back, with the menace pass of its stage, shrunk by
    its scale from the size ladder when it has one."""
    from PIL import Image
    folder = os.path.join(REF, "gfx", "pokemon", parent.lower())
    im = Image.open(os.path.join(folder, "front.png"))
    w = im.size[0]
    arr = np.array(im)
    frames = [arr[k * w:(k + 1) * w].astype(np.int8) for k in range(im.size[1] // w)]
    stage = faces.stage_of(name) if name else 4
    opts = MENACE.get(stage, MENACE[4])
    frames = menace.menace(frames, **opts)
    bim = Image.open(os.path.join(folder, "back.png"))
    back = menace.menace([np.array(bim).astype(np.int8)], step=opts["step"], size=opts["size"], spur_rows=(0.5,) if opts["spur_rows"] else ())[0]
    sc = load_sizes().get(name, {}).get("scale", 1.0) if (name and scaled) else 1.0
    if sc < 0.999:
        import ladder
        frames = ladder.shrink(frames, sc)
        back = ladder.shrink([back], sc)[0]
    used = len(changed_tiles(frames[0], frames[-1])) if len(frames) > 1 else 0
    return frames, back, used


def render_hand(name):
    """(frames, back, used) of a hand drawn species (handart.py): four frames of the front picture and the back, kept inside the tile budget, shrunk by the
    ladder scale like any other picture when its line needs the room."""
    h = handart.HAND[name]
    cvs = [h["front"](0.0, 0, 0), h["front"](1.0, 0, 0), h["front"](2.2, 0, 1), h["front"](3.4, 1, 0)]
    frames = [np.array(c.px, dtype=np.int8) for c in cvs]
    frames, used = enforce_budget(frames)
    back = np.array(h["back"]().px, dtype=np.int8)
    sc = load_sizes().get(name, {}).get("scale", 1.0)
    if sc < 0.999:
        import ladder
        frames = ladder.shrink(frames, sc)
        back = ladder.shrink([back], sc)[0]
    return frames, back, used


def render(name):
    if handart.is_hand(name) and not RECIPES[name].get("import_front"):
        return render_hand(name)
    par = derived_parent(name)
    if par:
        return render_derived(par, name)
    rec = RECIPES[name]
    pal = palette(rec, name=name)
    pal8 = [pal[1], pal[2]]
    need_rig = not rec.get("import_front") or not (rec.get("import_back") or rec.get("back_mirror"))
    r = make_rig(rec, name) if need_rig else None
    if rec.get("import_front"):
        # a finished sprite supplied by the author is the front picture
        kw = rec.get("import_kw") or {}
        base, mask = importer.convert(os.path.join(HERE, rec["import_front"]), pal8, **kw)
        frames = [base] + importer.bob_frames(base, mask, **rec.get("bob", {}))
    else:
        base = r.render("front")
        frames = [base] + [r.render("front", dict(p)) for p in (rec["poses"] or POSES)]
    frames, used = enforce_budget(frames)
    if rec.get("import_back"):
        back, _ = importer.convert(os.path.join(HERE, rec["import_back"]), pal8, size=48, **(rec.get("import_kw") or {}))
    elif rec.get("back_mirror") and rec.get("import_front"):
        back = importer.convert_mirror(os.path.join(HERE, rec["import_front"]), pal8, 48, drop_c2=rec["back_mirror"] == "drop", back=rec.get("back_view"), **(rec.get("import_kw") or {}))
    else:
        back = r.render("back")
    sc = load_sizes().get(name, {}).get("scale", 1.0)
    if rec.get("import_front") and sc < 0.999:
        # an imported picture is not drawn by the rig, so the size ladder shrinks it by rows and columns like a vanilla one
        import ladder
        frames = ladder.shrink(frames, sc)
        if rec.get("import_back") or rec.get("back_mirror"):
            back = ladder.shrink([back], sc)[0]
    return frames, back, used


def write_png(imgs, pal, path):
    n = imgs[0].shape[1]
    h = sum(i.shape[0] for i in imgs)
    im = Image.new("P", (n, h))
    flat = []
    for c in pal:
        flat += list(c)
    im.putpalette(flat + [0] * (768 - len(flat)))
    arr = np.concatenate(imgs, axis=0).astype(np.uint8)
    im.putdata(arr.ravel().tolist())
    im.save(path)


def source_hash(name):
    import hashlib
    h = hashlib.sha1(repr(sorted(RECIPES[name].items(), key=lambda kv: kv[0])).encode())
    h.update(repr(load_sizes().get(name)).encode())
    h.update(repr(lineage(name)).encode())
    h.update(repr(derived_parent(name)).encode())
    if handart.is_hand(name):
        h.update(handart.sources())
    h.update(open(os.path.join(HERE, "menace.py"), "rb").read())
    for f in ("sdf.py", "toon.py", "rig.py", "parts.py", "plans.py", "gen.py", "importer.py", "faces.py"):
        h.update(open(os.path.join(HERE, f), "rb").read())
    for key in ("import_front", "import_back"):
        if RECIPES[name].get(key):
            h.update(open(os.path.join(HERE, RECIPES[name][key]), "rb").read())
    return h.hexdigest()


def build(slug, out_dir):
    """Render slug's recipe into out_dir (front.png, back.png).  Skipped when the files are current (hash of recipe and engine sources)."""
    name = slug.upper()
    os.makedirs(out_dir, exist_ok=True)
    rec = RECIPES[name]
    hf = os.path.join(out_dir, ".gen_hash")
    hsh = source_hash(name)
    if os.path.exists(hf) and open(hf).read().strip() == hsh and all(os.path.exists(os.path.join(out_dir, f)) for f in ("front.png", "back.png")):
        return -1
    frames, back, used = render(name)
    par = derived_parent(name)
    if par:
        for f in ("anim.asm", "anim_idle.asm"):
            shutil.copyfile(os.path.join(REF, "gfx", "pokemon", par.lower(), f), os.path.join(out_dir, f))
    if handart.is_hand(name) and name in handart.ANIM:
        open(os.path.join(out_dir, "anim.asm"), "w").write(handart.ANIM[name])
    pal = palette(rec, name=name)
    write_shiny(name, out_dir)
    write_png(frames, pal, os.path.join(out_dir, "front.png"))
    write_png([back], pal, os.path.join(out_dir, "back.png"))
    open(hf, "w").write(hsh + "\n")
    return used


def sheet(names, path="/home/claude/scratch/spr/sheet.png", scale=4):
    import preview
    items = []
    for nm in names:
        frames, back, used = render(nm)
        pal = palette(RECIPES[nm], name=nm)
        items += [(frames[0], pal), (back, pal)]
        print(nm, "tiles", used)
    preview.sheet(items, path, scale=scale)


def _build_job(name):
    root = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
    return name, build(name.lower(), os.path.join(root, "gfx", "pokemon", name.lower()))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    names = [a.upper() for a in sys.argv[2:]] or list(RECIPES)
    if cmd == "sheet":
        sheet(names)
    elif cmd == "all":
        # render every recipe that is not current into gfx/pokemon/<slug>, two at a time
        from multiprocessing import Pool
        with Pool(2) as pool:
            for nm, used in pool.imap_unordered(_build_job, names):
                print(nm, "tiles" if used >= 0 else "current", used if used >= 0 else "")
    elif cmd == "stats":
        for nm in names:
            frames, back, used = render(nm)
            print(nm, used)
