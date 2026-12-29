import os, struct, re

fin = r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered'
dodi = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi'

# 1. Inspect strings in XNFSModFiles.asi and XNFS-ShaderLoader-Carbon.asi
for dll in ['XNFSModFiles.asi', 'XNFS-ShaderLoader-Carbon.asi']:
    p = os.path.join(fin, 'scripts', dll)
    data = open(p, 'rb').read()
    strs = [m.group().decode('ascii', 'ignore') for m in re.finditer(rb'[ -~]{4,}', data)]
    print(f'=== STRINGS IN {dll} ===')
    for s in strs:
        if any(k in s.lower() for k in ['mod', 'bun', 'sky', 'shader', 'ini', 'file', 'global', 'idi', 'err', 'fail', 'load', 'tpk', 'car', 'world']):
            print('  ', s)

# 2. Compare TRACKS\L5RA and TRACKS\L5RB subfolders
for sub in [r'TRACKS\L5RA', r'TRACKS\L5RB']:
    f1 = set(os.listdir(os.path.join(fin, sub)))
    f2 = set(os.listdir(os.path.join(dodi, sub)))
    print(f'=== {sub} diff === only_fin={f1-f2}, only_dodi={f2-f1}')
    for name in sorted(f1 & f2):
        s1 = os.path.getsize(os.path.join(fin, sub, name))
        s2 = os.path.getsize(os.path.join(dodi, sub, name))
        if s1 != s2:
            print(f'  SIZE DIFF {name}: fin={s1} dodi={s2}')

# 3. Check FIN GLOBALB.BUN vs DODI GLOBALB.BUN and FIN TRACKS\L5RA files
print('=== FIN vs DODI GLOBALB.BUN ===')
print('fin:', os.path.getsize(os.path.join(fin, 'GLOBAL', 'GLOBALB.BUN')), 'dodi:', os.path.getsize(os.path.join(dodi, 'GLOBAL', 'GLOBALB.BUN')))
