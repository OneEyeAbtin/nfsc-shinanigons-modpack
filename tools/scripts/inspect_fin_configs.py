import os, difflib

FIN  = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered"
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"

print("=== ROOT .DLL / .INI / .EXE / .ASI IN DODI vs FIN ===")
for label, root in [("FIN", FIN), ("DODI", DODI)]:
    items = sorted(f for f in os.listdir(root) if os.path.isfile(os.path.join(root, f)) and f.lower().endswith(('.dll', '.ini', '.asi', '.txt', '.log')))
    print(f"  {label}: {items}")

print("\n=== SCRIPTS/*.asi IN FIN vs DODI ===")
fin_asi  = sorted(f for f in os.listdir(os.path.join(FIN, 'scripts')) if f.lower().endswith('.asi'))
dodi_asi = sorted(f for f in os.listdir(os.path.join(DODI, 'scripts')) if f.lower().endswith('.asi'))
print("  FIN  ASI:", fin_asi)
print("  DODI ASI:", dodi_asi)
print("  IN FIN  ONLY:", sorted(set(fin_asi) - set(dodi_asi)))
print("  IN DODI ONLY:", sorted(set(dodi_asi) - set(fin_asi)))

def show_file(label, path):
    print(f"\n--- {label}: {os.path.basename(path)} ---")
    if not os.path.exists(path):
        print("  [DOES NOT EXIST]")
        return
    txt = open(path, 'r', encoding='utf-8', errors='replace').read()
    print(txt.strip()[:2000])

for rel in [
    "Read Me.txt",
    "NFS Carbon NFO.txt",
    "d3d9.ini",
    r"scripts\SpeedCarbonPhys.ini",
    r"scripts\NFSCHDReflections.ini",
    r"scripts\NFSCMBlurControl.ini",
    r"scripts\XNFSModFiles.ini",
    r"scripts\CustomHud.ini",
    r"scripts\nfsc_res.ini",
    r"scripts\modupdater.ini",
    r"scripts\Daytime mod\SpeedCarbonDaytime.ini",
]:
    show_file("FIN ", os.path.join(FIN, rel))
    if os.path.exists(os.path.join(DODI, rel)):
        # show diff if exists in DODI
        ft = open(os.path.join(FIN, rel), 'r', encoding='utf-8', errors='replace').read().splitlines()
        dt = open(os.path.join(DODI, rel), 'r', encoding='utf-8', errors='replace').read().splitlines()
        if ft != dt:
            print(f"  [DIFF vs DODI {rel}]:")
            for line in list(difflib.unified_diff(ft, dt, fromfile='FIN', tofile='DODI', lineterm='', n=1))[:60]:
                print("   ", line)
        else:
            print(f"  [IDENTICAL IN DODI]")

# Also check ReShade.ini / ReShade6 in DODI if present
for fn in ["ReShade.ini", "ReShadePreset.ini", r"scripts\NextGenFX.ini", r"scripts\NFSCNextGenFX.ini", r"scripts\ReShadePresetSwitcher.ini"]:
    p = os.path.join(DODI, fn)
    if os.path.exists(p):
        show_file("DODI", p)

# Check if DODI has ReShadePresets or d3d9* anywhere
for root_lbl, rdir in [("DODI", DODI)]:
    for dp, dns, fns in os.walk(rdir):
        for fn in fns:
            if any(k in fn.lower() for k in ('reshade', 'd3d9', 'nextgen', 'shader', 'phys', 'daytime')):
                rel = os.path.relpath(os.path.join(dp, fn), rdir)
                if not rel.lower().startswith('reshade-shaders\\'):
                    print(f"  [DODI MATCH] {rel} ({os.path.getsize(os.path.join(dp, fn)):,} B)")
