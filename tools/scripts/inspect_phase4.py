import os, struct, hashlib

u = r'<PROJECT_ROOT>\Shinanigons\_unpacked'
base_exe = r'<PROJECT_ROOT>\Shinanigons\BASE_NFSC\NFSC.exe'
pp_exe = os.path.join(u, 'project palmont', 'FIX', 'NFSC.exe')

for lbl, p in [('BASE NFSC.exe', base_exe), ('PP FIX NFSC.exe', pp_exe)]:
    with open(p, 'rb') as f:
        f.seek(0x3C)
        pe = struct.unpack('<I', f.read(4))[0]
        f.seek(pe + 4)
        _, _, _, _, _, _, chars = struct.unpack('<HHIIIHH', f.read(20))
    h = hashlib.sha256(open(p, 'rb').read()).hexdigest()[:12]
    print(f'{lbl}: size={os.path.getsize(p)}, chars=0x{chars:04X}, LAA={bool(chars & 0x20)}, sha256={h}')

print('\n=== Next Gen FX SUNRISE & REDUX tree ===')
ng = os.path.join(u, 'next gen fx', 'SUNRISE & REDUX')
for dp, dn, fn in os.walk(ng):
    for f in sorted(fn):
        print(' ', os.path.relpath(os.path.join(dp, f), ng))

print('\n=== Project Palmont FIX .nfsms ===')
pp_add = os.path.join(u, 'project palmont', 'FIX', 'Addition installations')
for fn in ['BetterWindEffect.nfsms', 'Better_flames.nfsms', 'PP_flares.nfsms']:
    p = os.path.join(pp_add, fn)
    lines = [l.strip() for l in open(p, errors='replace') if l.strip() and not l.strip().startswith('#')]
    print(f'  {fn}: {len(lines)} lines -> first: {lines[0] if lines else ""}')

print('\n=== SunRise.ini ===')
print(open(os.path.join(u, 'sunrise', 'SunRise', 'Binary', 'Files', 'SunRise.ini'), errors='replace').read()[:800])
