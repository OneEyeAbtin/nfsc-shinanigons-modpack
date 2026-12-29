import os, hashlib, json, re

FIN  = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered"
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"
SCR  = os.path.join(DODI, "scripts")

def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(1024*1024), b''): h.update(c)
    return h.hexdigest()

errors = []
def check(cond, msg):
    status = "PASS" if cond else "FAIL"
    print(f"  [{status}] {msg}")
    if not cond: errors.append(msg)

print("=== 1. EXACT BINARY/SHADER/CONFIG PARITY WITH FINILIZED ===")
for rf, rd in [
    ("IDI_SKY_FX", "IDI_SKY_FX"),
    (r"shaders\IDI_CAR_FX", r"shaders\IDI_CAR_FX"),
    (r"shaders\IDI_CARNORMALMAP_FX", r"shaders\IDI_CARNORMALMAP_FX"),
    (r"mods\SPHTSHADERS.BUN", r"mods\SPHTSHADERS.BUN"),
    (r"mods\WorldFiltersAndSky-Xan1242.bun", r"mods\WorldFiltersAndSky-Xan1242.bun"),
    (r"scripts\XNFS-ShaderLoader-Carbon.asi", r"scripts\XNFS-ShaderLoader-Carbon.asi"),
    (r"scripts\XNFSModFiles.asi", r"scripts\XNFSModFiles.asi"),
    (r"scripts\XNFSModFiles.ini", r"scripts\XNFSModFiles.ini"),
    (r"scripts\SpeedReflect.asi", r"scripts\SpeedReflect.asi"),
    (r"scripts\NFSCHDReflections.asi", r"scripts\NFSCHDReflections.asi"),
    (r"scripts\NFSCHDReflections.ini", r"scripts\NFSCHDReflections.ini"),
    (r"scripts\NFSCMBlurControl.asi", r"scripts\NFSCMBlurControl.asi"),
    (r"scripts\NFSCMBlurControl.ini", r"scripts\NFSCMBlurControl.ini"),
    (r"scripts\SpeedCarbonPhys.asi", r"scripts\SpeedCarbonPhys.asi"),
    (r"scripts\SpeedCarbonPhys.ini", r"scripts\SpeedCarbonPhys.ini"),
    ("d3d9.dll", r"scripts\ReShade.asi"),
    ("RESHADE_V1.ini", r"ReShadePresets\01_Dodi_V1_Remastered.ini"),
    ("RESHADE_V2.ini", r"ReShadePresets\02_Dodi_V2_Cinematic.ini"),
    ("RESHADE_V1_DAYTIME.ini", r"ReShadePresets\03_Dodi_V1_Daytime.ini"),
]:
    pf, pd = os.path.join(FIN, rf), os.path.join(DODI, rd)
    check(os.path.exists(pd) and md5(pf) == md5(pd), f"MD5 match: {rd}")

print("\n=== 2. ZERO CONFLICTING PLUGINS ===")
check(not os.path.exists(os.path.join(DODI, "d3d9.dll")), "No duplicate root d3d9.dll (ReShade loads cleanly via scripts\\ReShade.asi)")
check(not os.path.exists(os.path.join(SCR, "Texture_Shader_Loader_Carbon.asi")), "NextGenFX shader override disabled in Dodi")
check(not os.path.exists(os.path.join(SCR, "NFSCRoadReflectionControl.asi")), "RoadReflectionControl override disabled in Dodi")
check(not os.path.exists(os.path.join(SCR, "NFSCarbon.XboxRainDroplets.asi")), "XboxRainDroplets disabled in Dodi")

print("\n=== 3. RESHADE TECHNIQUES & PRESET PATHS ===")
for rs_ini in [os.path.join(DODI, "ReShade.ini"), os.path.join(SCR, "ReShade.ini")]:
    txt = open(rs_ini, "r", errors="ignore").read()
    m = re.search(r'(?im)^PresetPath=(.*)$', txt)
    pp = m.group(1).strip() if m else ""
    check(pp.endswith("01_Dodi_V1_Remastered.ini") and os.path.exists(pp), f"{os.path.relpath(rs_ini, DODI)} PresetPath exists: {os.path.basename(pp)}")

# Verify every shader .fx referenced in 01_Dodi_V1_Remastered.ini & 02_Dodi_V2_Cinematic.ini exists in reshade-shaders\Shaders\
all_fx = set()
for dp, _, fns in os.walk(os.path.join(DODI, "reshade-shaders", "Shaders")):
    for fn in fns:
        if fn.lower().endswith(".fx"):
            all_fx.add(fn.lower())
for preset in ["01_Dodi_V1_Remastered.ini", "02_Dodi_V2_Cinematic.ini", "03_Dodi_V1_Daytime.ini"]:
    ptxt = open(os.path.join(DODI, "ReShadePresets", preset), "r", errors="ignore").read()
    m = re.search(r'(?im)^Techniques=(.*)$', ptxt)
    techs = [t.split('@')[1].strip().lower() for t in m.group(1).split(',') if '@' in t] if m else []
    missing_fx = [fx for fx in techs if fx not in all_fx]
    check(len(missing_fx) == 0, f"{preset}: all {len(techs)} shader files found (missing={missing_fx})")

print("\n=== 4. PHYSICS, WIDESCREENFIX, TEXWIZARD & CARS ===")
ws = open(os.path.join(SCR, "NFSCarbon.WidescreenFix.ini"), "r", errors="ignore").read()
check(bool(re.search(r'(?im)^\s*SimRate\s*=\s*-1\b', ws)), "WidescreenFix SimRate = -1")
check(bool(re.search(r'(?im)^\s*CustomUserFilesDirectoryInGameDir\s*=\s*save\b', ws)), "WidescreenFix CustomUserFilesDirectoryInGameDir = save")
check(bool(re.search(r'(?im)^\s*ImproveGamepadSupport\s*=\s*0\b', ws)), "WidescreenFix ImproveGamepadSupport = 0 (XtendedInput active)")

tw_j = json.load(open(os.path.join(SCR, "TexWizard.json")))
meta_j = json.load(open(os.path.join(DODI, r"TRACKS\TexturePacks\DodiRemastered\meta.json")))
tpk_sz = os.path.getsize(os.path.join(DODI, r"TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN"))
check(tw_j.get("packs") == [r"TRACKS\TexturePacks\DodiRemastered"] and tpk_sz > 150_000_000, f"TexWizard -> DodiRemastered\\TEXTURES.BIN ({tpk_sz/1e6:.1f} MB)")

cars = [d for d in os.listdir(os.path.join(DODI, "CARS")) if os.path.isdir(os.path.join(DODI, "CARS", d))]
asis = sorted(f for f in os.listdir(SCR) if f.lower().endswith(".asi"))
print(f"\nActive scripts/*.asi ({len(asis)}): {asis}")
print(f"Total CARS folders: {len(cars)}")
print(f"ReShadePresets ({len(os.listdir(os.path.join(DODI, 'ReShadePresets')))}): {sorted(os.listdir(os.path.join(DODI, 'ReShadePresets')))}")
print(f"\nTOTAL ERRORS: {len(errors)}")
if errors:
    raise SystemExit(1)
