import os, hashlib, difflib

FIN  = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered"
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"

def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(1024*1024), b''): h.update(c)
    return h.hexdigest()

pairs = [
    (r"mods\WorldFiltersAndSky-Xan1242.bun", r"mods\WorldFiltersAndSky-Xan1242.bun"),
    (r"mods\SPHTSHADERS.BUN", r"mods\SPHTSHADERS.BUN"),
    (r"IDI_SKY_FX", r"IDI_SKY_FX"),
    (r"shaders\IDI_CAR_FX", r"shaders\IDI_CAR_FX"),
    (r"shaders\IDI_CARNORMALMAP_FX", r"shaders\IDI_CARNORMALMAP_FX"),
    (r"d3d9.dll", r"scripts\ReShade.asi"),
    (r"RESHADE_V1.ini", r"ReShadePresets\02_Dodi_V1_Remastered.ini"),
    (r"RESHADE_V2.ini", r"ReShadePresets\03_Dodi_V2_Cinematic.ini"),
    (r"scripts\XNFS-ShaderLoader-Carbon.asi", r"_disabled_asi\XNFS-ShaderLoader-Carbon.asi"),
]
print("=== EXACT MD5 PARITY CHECKS ===")
for rf, rd in pairs:
    pf, pd = os.path.join(FIN, rf), os.path.join(DODI, rd)
    if not os.path.exists(pd):
        print(f"  [MISSING] {rf} -> {rd}")
    else:
        eq = md5(pf) == md5(pd)
        print(f"  [{'MATCH' if eq else 'DIFF '}] {rf} vs {rd}")

print("\n=== FULL DIFF: scripts\\CustomHUD\\NFSH\\hud.ini ===")
ft = open(os.path.join(FIN, r"scripts\CustomHUD\NFSH\hud.ini"), 'r', errors='ignore').read().splitlines()
dt = open(os.path.join(DODI, r"scripts\CustomHUD\NFSH\hud.ini"), 'r', errors='ignore').read().splitlines()
for l in difflib.unified_diff(ft, dt, fromfile='FIN', tofile='DODI', lineterm='', n=1):
    print(" ", l)

print("\n=== FULL DIFF: scripts\\NFSCarbon.WidescreenFix.ini ===")
ft = open(os.path.join(FIN, r"scripts\NFSCarbon.WidescreenFix.ini"), 'r', errors='ignore').read().splitlines()
dt = open(os.path.join(DODI, r"scripts\NFSCarbon.WidescreenFix.ini"), 'r', errors='ignore').read().splitlines()
for l in difflib.unified_diff(ft, dt, fromfile='FIN', tofile='DODI', lineterm='', n=1):
    print(" ", l)

print("\n=== FULL DIFF: scripts\\ExtendedCustomization.ini ===")
ft = open(os.path.join(FIN, r"scripts\ExtendedCustomization.ini"), 'r', errors='ignore').read().splitlines()
dt = open(os.path.join(DODI, r"scripts\ExtendedCustomization.ini"), 'r', errors='ignore').read().splitlines()
for l in difflib.unified_diff(ft, dt, fromfile='FIN', tofile='DODI', lineterm='', n=1):
    print(" ", l)

# Also check v1 CarbonRemasteredTextures.tpf count vs DodiRemastered\TEXTURES.BIN
tpf1 = r"<SCRATCH_DIR>\tpf_v1_extracted"
tpf1_files = [f for f in os.listdir(tpf1) if not f.endswith('.txt') and not f.endswith('.def')]
print(f"\nTPF v1 extracted texture count: {len(tpf1_files)}")
