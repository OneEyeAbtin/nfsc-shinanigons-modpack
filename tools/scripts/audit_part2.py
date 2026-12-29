import os, hashlib, subprocess

root = r'<PROJECT_ROOT>'
u = os.path.join(root, 'Shinanigons', '_unpacked')

# 1. Check if RX7RZ exists in improvement mod v2 or raw base
print('=== CHECK RX7 / RX7RZ REFERENCES ===')
for label, base in [('RAW', os.path.join(root, 'raw', 'Need for Speed Carbon')),
                    ('IMP_MOD_V2', os.path.join(u, 'improvement mod v2')),
                    ('MAZDA_RX7', os.path.join(u, 'mazda rx7')),
                    ('RX7RZ_ADDON', os.path.join(u, 'Mazda RX7RZ (ADDON) + Rocketbunny kit'))]:
    hits = []
    for dp, dn, fn in os.walk(base):
        for name in dn + fn:
            if 'rx7' in name.lower():
                hits.append(os.path.relpath(os.path.join(dp, name), base))
    print(f'  {label}: {hits[:20]}')

# 2. Check improvement mod v2 Main.end & Main_Attribulator.nfsms
print('\n=== IMPROVEMENT MOD V2 Main.end ===')
with open(os.path.join(u, 'improvement mod v2', 'Files', 'Main.end'), 'r', errors='replace') as f:
    print(f.read()[:2500])

print('\n=== IMPROVEMENT MOD V2 Install Mod - Part 2 - Attribulator.nfsms ===')
with open(os.path.join(u, 'improvement mod v2', 'Install Mod - Part 2 - Attribulator.nfsms'), 'r', errors='replace') as f:
    print(f.read()[:1500])

# 3. Check EAC directories and Zonda F readme
print('\n=== EAC DIRECTORIES ===')
eac = os.path.join(u, 'elongated automobile catalogue', 'EAC')
for item in sorted(os.listdir(eac)):
    if os.path.isdir(os.path.join(eac, item)):
        print(' ', item)
zonda_rm = os.path.join(eac, '16_Zonda F', 'readme.txt')
if not os.path.exists(zonda_rm):
    for d in os.listdir(eac):
        if 'zonda' in d.lower():
            zonda_rm = os.path.join(eac, d, 'readme.txt')
            break
if os.path.exists(zonda_rm):
    print(f'\n--- {os.path.basename(os.path.dirname(zonda_rm))} readme.txt ---')
    with open(zonda_rm, 'r', errors='replace') as f:
        print(f.read()[:2000])

# 4. Check Rybetasz car pack cars
print('\n=== RYBETASZ CAR PACK (install.nfsms & install_pack.end) ===')
ryb = os.path.join(u, "Rybetasz's Addon Car Pack", "rybetasz's car pack")
for fn in ['install.nfsms', os.path.join('Data', 'Binary', 'install_pack.end')]:
    with open(os.path.join(ryb, fn), 'r', errors='replace') as f:
        print(f'--- {fn} ---')
        print(f.read()[:2000])

# 5. Check Agera full file tree
print('\n=== AGERA FULL TREE ===')
ag = os.path.join(u, 'agera')
for dp, dn, fn in os.walk(ag):
    for f in sorted(fn):
        print(' ', os.path.relpath(os.path.join(dp, f), ag))

# 6. Check Binary version / deps.json
print('\n=== BINARY VERSION ===')
bdeps = os.path.join(root, '<TOOLS_DIR>', 'Binary', 'Binary.deps.json')
with open(bdeps, 'r', errors='replace') as f:
    print(f.read()[:1000])

# 7. Check Attribulator.CLI apply-script-bin --help and profiles
cli = os.path.join(root, '<TOOLS_DIR>', 'OGVI', 'Attribulator.CLI.exe')
for args in [['apply-script-bin', '--help'], ['profiles']]:
    r = subprocess.run([cli] + args, capture_output=True, text=True)
    print(f'\n=== Attribulator.CLI {" ".join(args)} ===')
    print(r.stdout or r.stderr)

# 8. Check Cyberdized _zips exact parity with Main Files + Miscellaneous
print('\n=== CYBERDIZED _zips PARITY CHECK ===')
cz = os.path.join(u, 'Cyberdized Projekt', '_zips')
zip_files = {}
for sub in os.listdir(cz):
    sp = os.path.join(cz, sub)
    for dp, dn, fn in os.walk(sp):
        for f in fn:
            rel = os.path.relpath(os.path.join(dp, f), sp)
            zip_files[rel] = os.path.getsize(os.path.join(dp, f))
dir_files = {}
for sub in ['Main Files', 'Miscellaneous']:
    sp = os.path.join(u, 'Cyberdized Projekt', sub)
    for dp, dn, fn in os.walk(sp):
        for f in fn:
            rel = os.path.join(sub, os.path.relpath(os.path.join(dp, f), sp))
            dir_files[rel] = os.path.getsize(os.path.join(dp, f))
print(f'  Files in _zips: {len(zip_files)}, Files in Main+Misc: {len(dir_files)}')
print(f'  Only in _zips: {set(zip_files) - set(dir_files)}')
print(f'  Only in Main+Misc: {set(dir_files) - set(zip_files)}')
diffs = [k for k in set(zip_files) & set(dir_files) if zip_files[k] != dir_files[k]]
print(f'  Size diffs: {diffs}')

# 9. Check top-level of project root and finilized (read-only) to see if Project Palmont base is anywhere
print('\n=== PROJECT ROOT TOP LEVEL ===')
for item in sorted(os.listdir(root)):
    print(' ', item)
fin_tp = os.path.join(root, 'finilized', 'Need For Speed Carbon Remastered', 'TexturePacks')
if os.path.exists(fin_tp):
    print('=== finilized TexturePacks (READ-ONLY CHECK) ===')
    for item in sorted(os.listdir(fin_tp)):
        print(' ', item)
