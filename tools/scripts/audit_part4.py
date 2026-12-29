import os, shutil, re

root = r'<PROJECT_ROOT>'
u = os.path.join(root, 'Shinanigons', '_unpacked')

# 1. Remove duplicate _unpacked\Cyberdized Projekt\_zips (already verified 65/65 exact match with Main Files + Miscellaneous)
zips_dup = os.path.join(u, 'Cyberdized Projekt', '_zips')
if os.path.exists(zips_dup):
    shutil.rmtree(zips_dup)
    print('Cleaned duplicate _unpacked\\Cyberdized Projekt\\_zips (+2.88 GB reclaimed)')
total, used, free = shutil.disk_usage('.')
print(f'Disk Free now = {free/1e9:.2f} GB')

# 2. Check Unlimiter size vs ImpMod Unlimiter & ImpMod Main.end
unl_asi = os.path.join(u, 'unlimiter', 'Binary', 'scripts', 'NFSCUnlimiter.asi')
imp_asi = os.path.join(u, 'improvement mod v2', 'Files', 'ImprovementMod', 'scripts', 'NFSCUnlimiter.asi')
print(f'\nUnlimiter v4.0.0.402 asi: {os.path.getsize(unl_asi)} B')
print(f'ImpMod bundled Unlimiter asi: {os.path.getsize(imp_asi)} B')
imp_main = os.path.join(u, 'improvement mod v2', 'Files', 'ImprovementMod', 'Main.end')
with open(imp_main, 'r', errors='replace') as f:
    for line in f:
        if 'unlimiter' in line.lower() or 'file_copy' in line.lower() or 'scripts' in line.lower():
            print('  ImpMod Main.end:', line.strip())

# 3. List all cars in Rybetasz install_pack.end
ryb_end = os.path.join(u, "Rybetasz's Addon Car Pack", "rybetasz's car pack", 'Data', 'Binary', 'install_pack.end')
print('\n=== RYBETASZ CARS (from add_string CARNAME_) ===')
with open(ryb_end, 'r', errors='replace') as f:
    txt = f.read()
for m in re.finditer(r'add_string\s+\S+\s+\S+\s+\S+\s+\S+\s+(CARNAME_\S+)\s+"([^"]+)"', txt):
    print(f'  {m.group(1)} = "{m.group(2)}"')
print('  CarTypeInfos in Rybetasz:', sorted(set(re.findall(r'CarTypeInfos\s+\S+\s+(\S+)|CarTyp\\(\S+)\.BIN', txt, re.I))))

# 4. Check RemasteredUI main.end for version/combobox/special keywords
rui = os.path.join(u, 'remastered ui', 'RemasteredUI', 'assets', 'main.end')
print('\n=== REMASTERED UI directives ===')
with open(rui, 'r', errors='replace') as f:
    for i, line in enumerate(f, 1):
        s = line.strip()
        if any(s.lower().startswith(k) for k in ('version', 'combobox', 'checkbox', 'radiobutton', 'option', 'if ', 'speedreflect')):
            print(f'  L{i}: {s}')

# 5. Check SunRise main.end and TimeOfNight main.end for conflicts
for label, rel in [
    ('SunRise', r'sunrise\SunRise\Binary\main.end'),
    ('TimeOfNight', r'time of night\Binary\main.end'),
    ('NextGenFX Filter', r'next gen fx\Filter\BinaryPart\install.end'),
    ('NextGenFX Flares', r'next gen fx\Flares\BinaryPart\install.end'),
    ('StylePoint', r'style point\StylePoint\Binary\main.end'),
    ('AnimeWraps', r'anime wraps\necessary\launch.end'),
]:
    p = os.path.join(u, rel)
    print(f'\n=== {label} ({rel}) ===')
    with open(p, 'r', errors='replace') as f:
        print(f.read()[:1200])
