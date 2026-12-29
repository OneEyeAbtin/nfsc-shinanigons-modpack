import os, hashlib, struct, re

SCR = r"<SCRATCH_DIR>\new_mods_batch"
RDX = os.path.join(SCR, r"redux\Need for Speed Carbon REDUX 2.1.3 - Main - ModdedFiles")
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"
CYB  = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk"

def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(1024*1024), b''): h.update(c)
    return h.hexdigest()

# 1. Compare NextGenFX v3.0 (1) against Cyberpunk's installed NextGenFX v3.0
ng_new = os.path.join(SCR, r"nextgenfx\VANILLA")
print("=== NEXTGENFX v3.0 (1) vs CYBERPUNK INSTALLED ===")
for rel in [
    r"SCRIPTS\Texture_Shader_Loader_Carbon.asi",
    r"FX\visualtreatment.fx",
    r"FX\particles.fx",
    r"FX\screeneffect.fx",
    r"FX\MODULES\visualtreatment.h",
    r"FX\TEXTURES\custom_tex1.png",
]:
    p1 = os.path.join(ng_new, rel)
    p2 = os.path.join(CYB, rel)
    if not os.path.exists(p2):
        # try lowercase scripts/FX
        print(f"  [MISSING_IN_CYB] {rel}")
    else:
        eq = md5(p1) == md5(p2)
        print(f"  [{'IDENTICAL' if eq else 'DIFFERENT'}] {rel} (new={os.path.getsize(p1):,}, cyb={os.path.getsize(p2):,})")

# Check if CYB already has NextGenFX\FX\TEXTURES\LUTs\
for root_lbl, root in [("CYB", CYB), ("DODI", DODI)]:
    luts_d = os.path.join(root, r"FX\TEXTURES\LUTs")
    print(f"  {root_lbl} FX\\TEXTURES\\LUTs exists: {os.path.exists(luts_d)}", os.listdir(luts_d) if os.path.exists(luts_d) else [])

# 2. Check Redux SHADERS\ (9 files) — are they compiled FXO or HLSL text? Compare against DODI & CYB SHADERS\
print("\n=== REDUX SHADERS\\ (9 files) ===")
for fn in sorted(os.listdir(os.path.join(RDX, "SHADERS"))):
    fp = os.path.join(RDX, "SHADERS", fn)
    head = open(fp, "rb").read(120)
    is_txt = all(32 <= b < 127 or b in (9, 10, 13) for b in head[:40])
    d_ex = os.path.exists(os.path.join(DODI, "shaders", fn))
    c_ex = os.path.exists(os.path.join(CYB,  "shaders", fn))
    print(f"  {fn:30s} {os.path.getsize(fp):6d} B  text={is_txt}  inDodi={d_ex}  inCyb={c_ex}  preview={head[:45]!r}")

# 3. Check Redux TRACKS\L5RA\ (3 files) — verify they ONLY contain UI map textures (no world/road textures!)
print("\n=== REDUX TRACKS\\L5RA\\ CONTENTS ===")
NAME_RE = re.compile(rb'[A-Za-z0-9]{2,6}_[A-Za-z0-9_]{2,45}\x00')
for fn in sorted(os.listdir(os.path.join(RDX, r"TRACKS\L5RA"))):
    fp = os.path.join(RDX, r"TRACKS\L5RA", fn)
    d = open(fp, "rb").read()
    names = sorted(set(m.group()[:-1].decode('ascii', errors='ignore') for m in NAME_RE.finditer(d)))
    print(f"  {fn:38s} {len(d)/1e6:5.2f} MB  TPK names ({len(names)}): {names[:10]}")

# 4. Check Redux CARS\VINYLS\VINYLS.BIN vs DODI CARS\VINYLS\VINYLS.BIN
print("\n=== VINYLS.BIN COMPARISON ===")
for lbl, p in [
    ("REDUX", os.path.join(RDX, r"CARS\VINYLS\VINYLS.BIN")),
    ("DODI ", os.path.join(DODI, r"CARS\VINYLS\VINYLS.BIN")),
    ("CYB  ", os.path.join(CYB,  r"CARS\VINYLS\VINYLS.BIN")),
]:
    print(f"  {lbl}: {os.path.getsize(p)/1e6:6.2f} MB")

# 5. Check the 5 requested Redux cars files
print("\n=== 5 REDUX CARS FILES ===")
for car in ["3000GT4", "FC", "GTR12", "S2000", "SILVIAS14"]:
    cp = os.path.join(RDX, "CARS", car)
    fs = sorted((f, os.path.getsize(os.path.join(cp, f))) for f in os.listdir(cp))
    print(f"  {car:12s}: {fs}")

# 6. Check current NFSCFELoader.ini in DODI & CYB (for NFS No Limits Garages Pack!)
for lbl, root in [("DODI", DODI), ("CYB", CYB)]:
    fp = os.path.join(root, r"scripts\NFSCFELoader.ini")
    print(f"\n=== {lbl} scripts\\NFSCFELoader.ini ===")
    if os.path.exists(fp):
        print(open(fp, 'r', errors='ignore').read()[:400])
    else:
        print("  [MISSING]")
