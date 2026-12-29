import os, re

SCR = r"<SCRATCH_DIR>\new_mods_batch"
RDX = os.path.join(SCR, r"redux\Need for Speed Carbon REDUX 2.1.3 - Main - ModdedFiles")
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"

# 1. Inspect strings inside Redux SHADERS\ to see if they need SunRise.asi uniforms!
print("=== REDUX SHADERS UNIFORM/CONSTANT STRINGS ===")
STR_RE = re.compile(rb'[A-Za-z_][A-Za-z0-9_]{3,40}')
for fn in sorted(os.listdir(os.path.join(RDX, "SHADERS"))):
    d = open(os.path.join(RDX, "SHADERS", fn), "rb").read()
    strs = sorted(set(m.group().decode() for m in STR_RE.finditer(d)))
    sun = [s for s in strs if any(k in s.lower() for k in ('sun', 'day', 'time', 'sky', 'rise', 'tod', 'custom', 'ngfx'))]
    print(f"  {fn:28s}: {len(strs):3d} syms | sun/custom={sun[:12]}")

# 2. Check existing ExtendedCustomizationCars in DODI vs REDUX
d_ecc = os.path.join(DODI, r"scripts\ExtendedCustomizationCars")
r_ecc = os.path.join(RDX, r"SCRIPTS\ExtendedCustomizationCars")
d_set = set(os.listdir(d_ecc)) if os.path.exists(d_ecc) else set()
r_set = set(os.listdir(r_ecc)) if os.path.exists(r_ecc) else set()
print(f"\n=== ExtendedCustomizationCars: DODI={len(d_set)}, REDUX={len(r_set)}, NEW_IN_REDUX={len(r_set - d_set)} ===")
print("  NEW:", sorted(r_set - d_set))
print("  EXISTING IN DODI:", sorted(d_set))
