"""Part of reference study 2 (docs/REFERENCE_STUDY_2.md). Renders the sprites of a ROM that differ from vanilla as a contact sheet (grayscale, kept in scratch, never committed)."""
import sys
from PIL import Image
from sprites_scan import *
R="/home/claude/pokecrystal/"
SH=[255,170,85,0]
def gfx(rom,e):
    a=e["bank"]*0x4000+(e["ptr"]-0x4000); n={1:24,2:12,3:4}[e["type"]]*16
    return rom[a:a+n]
def draw(d, type_):
    tiles=len(d)//16; frames=tiles//4
    im=Image.new("L",(16*frames,16),255); px=im.load()
    for f in range(frames):
        for t in range(4):
            tn=f*4+t; tx,ty=t%2,t//2
            for r in range(8):
                for c in range(8):
                    lo=d[tn*16+2*r]; hi=d[tn*16+2*r+1]
                    px[f*16+tx*8+c, ty*8+r]=SH[((lo>>(7-c))&1)|(((hi>>(7-c))&1)<<1)]
    return im
def load(name,p):
    rom=open(R+p,"rb").read(); i,n=find_table(rom); return rom, entries(rom,i,n)
if __name__=="__main__":
    vr,ve=load("vanilla","Pokemon - Crystal Version (USA, Europe) (Rev 1).gbc")
    vset={gfx(vr,e) for e in ve}
    ar,ae=load("ambrosia","research/roms/ambrosia-v3.2.0.gbc")
    newi=[k for k,e in enumerate(ae) if gfx(ar,e) not in vset]
    print("Ambrosia sprites",len(ae),"identical to a vanilla sprite:",len(ae)-len(newi),"new or edited:",len(newi), "indices", newi)
    cr,ce=load("c16","crystal16-bit.gbc"); cnew=[k for k,e in enumerate(ce) if gfx(cr,e) not in vset]
    print("c16 sprites",len(ce),"new or edited:",len(cnew),cnew)
    rows=[draw(gfx(ar,ae[k]),ae[k]["type"]) for k in newi]
    S=3; W=max(r.size[0] for r in rows); cols=4; cell=W*S+10
    nrow=(len(rows)+cols-1)//cols
    sheet=Image.new("L",(cols*cell,nrow*(16*S+10)),230)
    for i,r in enumerate(rows):
        sheet.paste(r.resize((r.size[0]*S,16*S),Image.NEAREST),((i%cols)*cell+4,(i//cols)*(16*S+10)+4))
    sheet.save("/home/claude/scratch/refs/amb_new_sprites.png"); print(sheet.size)
