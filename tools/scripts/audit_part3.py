import os, subprocess, hashlib

root = r'<PROJECT_ROOT>'
u = os.path.join(root, 'Shinanigons', '_unpacked')
seven_z = r'C:\Program Files (x86)\7-Zip\7z.exe'

# 1. List Free Files Downloaded.zip
ffd = os.path.join(root, 'Free Files Downloaded.zip')
if os.path.exists(ffd):
    print(f'=== Free Files Downloaded.zip ({os.path.getsize(ffd)/1048576:.1f} MB) ===')
    r = subprocess.run([seven_z, 'l', ffd], capture_output=True, text=True)
    lines = r.stdout.splitlines()
    print('\n'.join(lines[:70]))
    if len(lines) > 70: print(f'... ({len(lines)-70} more lines)')

# 2. Check EC inside Improvement Mod V2 vs standalone 4.0.4
ec_std = os.path.join(u, 'extended customization', 'ExtendedCustomization', 'Binary', 'Files', 'ExtendedCustomization.asi')
if os.path.exists(ec_std):
    print(f'\nStandalone EC 4.0.4.asi: {os.path.getsize(ec_std)} bytes, sha256={hashlib.sha256(open(ec_std,"rb").read()).hexdigest()[:12]}')
print('ImpMod scripts/inis:')
imp_root = os.path.join(u, 'improvement mod v2')
for dp, dn, fn in os.walk(imp_root):
    for f in fn:
        if f.lower().endswith(('.asi', '.ini')):
            fp = os.path.join(dp, f)
            h = hashlib.sha256(open(fp,'rb').read()).hexdigest()[:12]
            print(f'  {os.path.relpath(fp, imp_root)} ({os.path.getsize(fp)} B, {h})')

# 3. Check RemasteredUI main.end header & version line
rui = os.path.join(u, 'remastered ui', 'RemasteredUI', 'assets', 'main.end')
print('\n=== RemasteredUI main.end (first 35 lines) ===')
with open(rui, 'r', errors='replace') as f:
    print(''.join(f.readlines()[:35]))

# 4. Check Rybetasz full car list
ryb_nfsms = os.path.join(u, "Rybetasz's Addon Car Pack", "rybetasz's car pack", 'install.nfsms')
print('\n=== Rybetasz install.nfsms ui_controls ===')
with open(ryb_nfsms, 'r', errors='replace') as f:
    for line in f:
        if 'ui_' in line.lower():
            print(' ', line.strip())

# 5. Check Terzo ADDON full file list
print('\n=== Terzo ADDON full tree ===')
t_add = os.path.join(u, 'Lamborghini Terzo Millennio[+ADDON]', 'ADDON')
for dp, dn, fn in os.walk(t_add):
    for f in sorted(fn):
        print(' ', os.path.relpath(os.path.join(dp, f), t_add))

# 6. Check all top-level .nfsms files for ui_control
print('\n=== ALL .nfsms INTERACTIVITY CHECK ===')
for mod in sorted(os.listdir(u)):
    md = os.path.join(u, mod)
    if not os.path.isdir(md): continue
    for dp, dn, fn in os.walk(md):
        if '_zips' in dp: continue
        for f in sorted(fn):
            if f.lower().endswith('.nfsms'):
                fp = os.path.join(dp, f)
                rel = os.path.relpath(fp, u)
                txt = open(fp, 'r', errors='replace').read()
                has_ui = ('ui_control' in txt.lower() or 'ui_option' in txt.lower())
                if dp.count(os.sep) <= md.count(os.sep) + 2:
                    if 'improvement mod v2\\Files\\' not in rel and 'Alternative colors' not in rel:
                        tag = 'INTERACTIVE' if has_ui else 'DIRECT'
                        print(f'  [{tag}] {rel}')

# 7. Check dinput8.dll sizes/hashes
print('\n=== dinput8.dll COMPARISON ===')
raw_d = os.path.join(root, 'raw', 'Need for Speed Carbon', 'dinput8.dll')
print(f'  RAW: {os.path.getsize(raw_d)} B, sha256={hashlib.sha256(open(raw_d,"rb").read()).hexdigest()[:12]}')
for dp, dn, fn in os.walk(u):
    if '_zips' in dp: continue
    for f in fn:
        if f.lower() == 'dinput8.dll':
            fp = os.path.join(dp, f)
            print(f'  {os.path.relpath(fp, u)}: {os.path.getsize(fp)} B, sha256={hashlib.sha256(open(fp,"rb").read()).hexdigest()[:12]}')

# 8. Check SavePatcher Config folder
sp_cfg = os.path.join(root, 'installed', 'save patcher', 'NFSC-SavePatcher', 'Config')
print('\n=== SAVE PATCHER CONFIG ===')
print('  Files:', os.listdir(sp_cfg) if os.path.exists(sp_cfg) else 'MISSING')
