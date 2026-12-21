"""Part of reference study 2 (docs/REFERENCE_STUDY_2.md). Finds the overworld sprite table (6 byte entries) by structure and counts types and tile lengths."""
import sys
from collections import Counter
def find_table(rom):
    nb=len(rom)//0x4000; best=(0,0)
    def ok(i):
        p=rom[i]|rom[i+1]<<8; ln=rom[i+2]; bk=rom[i+3]; ty=rom[i+4]; pl=rom[i+5]
        return 0x4000<=p<0x8000 and ln%16==0 and 16<=ln<=240 and 1<=bk<nb and 1<=ty<=3 and pl<16
    i=0
    while i<len(rom)-6:
        if ok(i):
            j=i;n=0
            while j<len(rom)-6 and ok(j): n+=1;j+=6
            if n>best[1]: best=(i,n)
            i=j
        else: i+=1
    return best
def entries(rom,i,n):
    out=[]
    for k in range(n):
        r=rom[i+6*k:i+6*k+6]; out.append(dict(ptr=r[0]|r[1]<<8,length=r[2],bank=r[3],type=r[4],pal=r[5]))
    return out
if __name__=="__main__":
    for name,p in [("vanilla","Pokemon - Crystal Version (USA, Europe) (Rev 1).gbc"),("ambrosia","research/roms/ambrosia-v3.2.0.gbc"),("c16","crystal16-bit.gbc")]:
        rom=open("/home/claude/pokecrystal/"+p,"rb").read(); i,n=find_table(rom); e=entries(rom,i,n)
        print(name,"sprite table at",hex(i),"entries",n,"types",dict(Counter(x["type"] for x in e)),"tile counts",dict(Counter(x["length"]//16 for x in e)))
