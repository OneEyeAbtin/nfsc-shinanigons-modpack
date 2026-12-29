import os, subprocess

root = r'<PROJECT_ROOT>'
unpacked = os.path.join(root, 'Shinanigons', '_unpacked')

def read_txt(path, max_chars=4000):
    try:
        with open(path, 'r', encoding='utf-8', errors='replace') as f:
            data = f.read()
        if len(data) > max_chars:
            return data[:max_chars] + f'\n... [TRUNCATED, total {len(data)} chars]'
        return data
    except Exception as e:
        return f'[ERROR reading {path}: {e}]'

def dir_size(p):
    t = 0
    for dp, dn, fn in os.walk(p):
        for f in fn:
            try: t += os.path.getsize(os.path.join(dp, f))
            except: pass
    return t

print(f'RAW BASE SIZE: {dir_size(os.path.join(root, "raw", "Need for Speed Carbon"))/1048576:.1f} MB')
print(f'UNPACKED TOTAL SIZE: {dir_size(unpacked)/1048576:.1f} MB')

print('\n=== SEARCH FOR OMT / MOD TOOLS IN ROOT ===')
for dp, dn, fn in os.walk(root):
    if '_unpacked' in dp or 'finilized' in dp: continue
    for f in fn:
        fl = f.lower()
        if any(k in fl for k in ('omt', 'object', 'ogvi', 'binary', 'vlt', 'attribulator')):
            if fl.endswith(('.exe', '.zip', '.7z', '.rar')):
                print(' ', os.path.join(dp, f))

cli = os.path.join(root, '<TOOLS_DIR>', 'OGVI', 'Attribulator.CLI.exe')
print('\n=== ATTRIBULATOR CLI HELP ===')
r = subprocess.run([cli, '--help'], capture_output=True, text=True)
print(r.stdout)
if r.stderr: print('STDERR:', r.stderr)
r2 = subprocess.run([cli, 'apply-script', '--help'], capture_output=True, text=True)
print('--- apply-script --help ---')
print(r2.stdout or r2.stderr)

print('\n=== CYBERDIZED _zips vs Main Files / Miscellaneous ===')
cz = os.path.join(unpacked, 'Cyberdized Projekt', '_zips')
for sub in sorted(os.listdir(cz)):
    sp = os.path.join(cz, sub)
    print(f'  {sub}: {dir_size(sp)/1048576:.1f} MB -> {sorted(os.listdir(sp))}')
print(f'  Main Files: {dir_size(os.path.join(unpacked, "Cyberdized Projekt", "Main Files"))/1048576:.1f} MB')
print(f'  Miscellaneous: {dir_size(os.path.join(unpacked, "Cyberdized Projekt", "Miscellaneous"))/1048576:.1f} MB')

print('\n=== IMPROVEMENT MOD ModCompatibility ===')
mc = os.path.join(unpacked, 'improvement mod v2', 'ModCompatibility')
if os.path.exists(mc):
    for dp, dn, fn in os.walk(mc):
        rel = os.path.relpath(dp, mc)
        for f in sorted(fn):
            print(' ', os.path.join(rel, f))

print('\n=== PROJECT PALMONT ALL FILES ===')
pp = os.path.join(unpacked, 'project palmont')
for dp, dn, fn in os.walk(pp):
    rel = os.path.relpath(dp, pp)
    for f in sorted(fn):
        fp = os.path.join(dp, f)
        print(f'  {os.path.join(rel, f)} ({os.path.getsize(fp)/1048576:.2f} MB)')

print('\n=== MAZDA RX7RZ ALL FILES ===')
rxz = os.path.join(unpacked, 'Mazda RX7RZ (ADDON) + Rocketbunny kit')
for dp, dn, fn in os.walk(rxz):
    rel = os.path.relpath(dp, rxz)
    for f in sorted(fn):
        fp = os.path.join(dp, f)
        print(f'  {os.path.join(rel, f)} ({os.path.getsize(fp)/1048576:.2f} MB)')
