import os

FIN  = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered"
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"

print("=== FIN RESHADE_V1.ini Techniques ===")
for fn in ["RESHADE_V1.ini", "RESHADE_V2.ini", "RESHADE_V1_DAYTIME.ini"]:
    p = os.path.join(FIN, fn)
    for line in open(p, 'r', errors='ignore'):
        if line.startswith(('Techniques=', 'TechniqueSorting=')):
            print(f"  {fn}: {line.strip()[:180]}")

print("\n=== DODI scripts\\ReShade.ini PresetPath & SearchPaths ===")
for line in open(os.path.join(DODI, r"scripts\ReShade.ini"), 'r', errors='ignore'):
    if any(k in line for k in ('PresetPath', 'EffectSearchPaths', 'TextureSearchPaths', 'Key', 'FPSLimit', 'SkipLoading')):
        print(" ", line.strip())

print("\n=== DODI ReShadePresets folder ===")
rp = os.path.join(DODI, "ReShadePresets")
if os.path.exists(rp):
    for fn in sorted(os.listdir(rp)):
        fp = os.path.join(rp, fn)
        tech = ""
        for line in open(fp, 'r', errors='ignore'):
            if line.startswith('Techniques='):
                tech = line.strip()[:140]
                break
        print(f"  {fn:35s} {tech}")

print("\n=== FIN d3d9.log (errors/warnings/loaded fx) ===")
for line in open(os.path.join(FIN, "d3d9.log"), 'r', errors='ignore'):
    if any(k in line for k in ('Initializing', 'Successfully loaded', 'ERROR', 'Preset', 'MultiSample', 'BackBuffer', 'Creating')):
        print(" ", line.strip()[:140])

print("\n=== DODI scripts\\ShaderLoader.log (first 60 lines) ===")
sl = os.path.join(DODI, r"scripts\ShaderLoader.log")
if os.path.exists(sl):
    for line in open(sl, 'r', errors='ignore').readlines()[:60]:
        print(" ", line.rstrip())

print("\n=== DODI vs FIN NFSCarbon.WidescreenFix.ini & NFSCExtraOptionsSettings.ini DIFFS ===")
import difflib
for rel in [r"scripts\NFSCarbon.WidescreenFix.ini", r"scripts\NFSCExtraOptionsSettings.ini", r"scripts\NFSCUnlimiterSettings.ini"]:
    ft = open(os.path.join(FIN, rel), 'r', errors='ignore').read().splitlines()
    dt = open(os.path.join(DODI, rel), 'r', errors='ignore').read().splitlines()
    print(f"\n--- DIFF {rel} ---")
    for line in list(difflib.unified_diff(ft, dt, fromfile='FIN', tofile='DODI', lineterm='', n=0))[:80]:
        print(" ", line)
