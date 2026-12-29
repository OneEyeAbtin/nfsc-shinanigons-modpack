import os, re

u = r'<PROJECT_ROOT>\Shinanigons\_unpacked'

for label, rel in [
    ('AGERA _Setup.end', r'agera\AGERA MOD\Main\_Setup.end'),
    ('MAZDA_RX7 main.end', r'mazda rx7\RX7\Binary\main.end'),
    ('RYBETASZ install_pack.end (CONSS10+tail)', r"Rybetasz's Addon Car Pack\rybetasz's car pack\Data\Binary\install_pack.end"),
]:
    p = os.path.join(u, rel)
    print(f'=== {label} ===')
    txt = open(p, 'r', errors='replace').read()
    if 'CONSS10' in txt:
        idx = txt.find('CONSS10')
        print(txt[max(0, idx-40):idx+1800])
    else:
        print(txt[:1800])

# Inspect RX7RZ GEOMETRY.bin for part names
geo = os.path.join(u, 'Mazda RX7RZ (ADDON) + Rocketbunny kit', 'RZ Version 2.0', 'CARS', 'RX7RZ', 'GEOMETRY.bin')
data = open(geo, 'rb').read()
parts = sorted(set(s.decode() for s in re.findall(rb'RX7RZ_[A-Z0-9_]{3,}', data)))
print(f'\n=== RX7RZ GEOMETRY.bin part names ({len(parts)}) ===')
for p in parts[:45]:
    print(' ', p)
if len(parts) > 45:
    print(f'  ... ({len(parts)-45} more)')
# Also check RX7_ part names if any
rx7p = sorted(set(s.decode() for s in re.findall(rb'RX7_[A-Z0-9_]{3,}', data)))
print(f'  RX7_ matches in RX7RZ GEOMETRY.bin: {len(rx7p)} -> {rx7p[:10]}')
