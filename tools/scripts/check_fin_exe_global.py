import os, struct, hashlib

FIN = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered"
RAW = r"<PROJECT_ROOT>\raw\Need for Speed Carbon"
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"

# 1. Check NFSC.exe byte differences between FIN, RAW, and DODI
b_fin  = open(os.path.join(FIN, "NFSC.exe"), "rb").read()
b_raw  = open(os.path.join(RAW, "NFSC.exe"), "rb").read()
b_dodi = open(os.path.join(DODI, "NFSC.exe"), "rb").read()
diffs_fr = [(i, b_raw[i], b_fin[i]) for i in range(min(len(b_raw), len(b_fin))) if b_raw[i] != b_fin[i]]
diffs_fd = [(i, b_dodi[i], b_fin[i]) for i in range(min(len(b_dodi), len(b_fin))) if b_dodi[i] != b_fin[i]]
print(f"NFSC.exe len: RAW={len(b_raw)}, FIN={len(b_fin)}, DODI={len(b_dodi)}")
print(f"  FIN vs RAW  diff bytes: {len(diffs_fr)} -> {diffs_fr[:20]}")
print(f"  FIN vs DODI diff bytes: {len(diffs_fd)} -> {diffs_fd[:20]}")

# 2. Inspect GLOBAL\ingamec.bun (what chunk IDs and strings are in it?)
igc = open(os.path.join(FIN, r"GLOBAL\ingamec.bun"), "rb").read()
print(f"\nFIN GLOBAL\\ingamec.bun ({len(igc):,} B): top chunks:")
pos = 0
while pos + 8 <= len(igc):
    cid, csz = struct.unpack_from('<II', igc, pos)
    print(f"  @0x{pos:06X} id=0x{cid:08X} sz={csz:,}")
    pos += 8 + csz
    if pos > len(igc): break

# 3. Check what textures in FIN GLOBAL\GLOBALB.LZC, GLOBALA.BUN, InGameA.bun, InGameB.lzc differ from RAW!
# (quick scan of TPK names + bin sizes)
for fn in [r"GLOBAL\GLOBALA.BUN", r"GLOBAL\InGameA.bun", r"GLOBAL\InGameB.bun", r"GLOBAL\InGameB.lzc", r"GLOBAL\GlobalB.lzc"]:
    fp_f = os.path.join(FIN, fn)
    fp_r = os.path.join(RAW, fn)
    fp_d = os.path.join(DODI, fn)
    print(f"  {fn:22s}: RAW={os.path.getsize(fp_r):11,d}  FIN={os.path.getsize(fp_f):11,d}  DODI={os.path.getsize(fp_d):11,d}")
