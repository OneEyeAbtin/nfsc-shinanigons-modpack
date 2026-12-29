import os, shutil, struct, re

root = r'<PROJECT_ROOT>'
raw_game = os.path.join(root, 'raw', 'Need for Speed Carbon')
shina = os.path.join(root, 'Shinanigons')
base = os.path.join(shina, 'BASE_NFSC')
u = os.path.join(shina, '_unpacked')
ed_dir = os.path.join(shina, '_tools', 'Ed')

# 1. Copy raw base -> BASE_NFSC (fresh)
if os.path.exists(base):
    print(f'BASE_NFSC already exists at {base} — skipping fresh copy')
else:
    print(f'Copying {raw_game} -> {base} ...')
    shutil.copytree(raw_game, base)
    print('Copy complete!')

# 2. Verify PE LAA flag on BASE_NFSC\NFSC.exe and dinput8.dll
exe_path = os.path.join(base, 'NFSC.exe')
with open(exe_path, 'rb') as f:
    f.seek(0x3C)
    pe_off = struct.unpack('<I', f.read(4))[0]
    f.seek(pe_off + 4)
    _, _, _, _, _, _, chars = struct.unpack('<HHIIIHH', f.read(20))
    laa = bool(chars & 0x0020)
dinput_sz = os.path.getsize(os.path.join(base, 'dinput8.dll'))
print(f'VERIFY NFSC.exe: chars=0x{chars:04X}, LAA={laa}')
print(f'VERIFY dinput8.dll: {dinput_sz} bytes (preserved)')

def merge_copy(src_dir, dst_dir, skip_names=None):
    skip = {s.lower() for s in (skip_names or [])}
    count = 0
    for dp, dn, fn in os.walk(src_dir):
        rel = os.path.relpath(dp, src_dir)
        target_dp = dst_dir if rel == '.' else os.path.join(dst_dir, rel)
        os.makedirs(target_dp, exist_ok=True)
        for f in fn:
            if f.lower() in skip:
                print(f'  SKIP (preserving newer): {f}')
                continue
            shutil.copy2(os.path.join(dp, f), os.path.join(target_dp, f))
            count += 1
    return count

# 3. Pure-copy scripts (in exact order, NEVER downgrading dinput8.dll)
# 3a. extra options
c = merge_copy(os.path.join(u, 'extra options', 'Main Files'), base, skip_names=['dinput8.dll'])
print(f'Installed extra options: {c} files')

# 3b. hud adapter
shutil.copy2(os.path.join(u, 'hud adapter', 'NFSCHUDAdapter.asi'), os.path.join(base, 'scripts', 'NFSCHUDAdapter.asi'))
print('Installed hud adapter: 1 file')

# 3c. motion blur control
c = merge_copy(os.path.join(u, 'motion blur control', 'Install'), base, skip_names=['dinput8.dll'])
print(f'Installed motion blur control: {c} files')

# 3d. Infinite Autosculpt Sliders
c = merge_copy(os.path.join(u, 'Infinite Autosculpt Sliders', 'Files'), base, skip_names=['dinput8.dll'])
print(f'Installed Infinite Autosculpt Sliders: {c} files')

# 3e. xinput
c = merge_copy(os.path.join(u, 'xinput', 'GLOBAL'), os.path.join(base, 'GLOBAL'))
c += merge_copy(os.path.join(u, 'xinput', 'scripts'), os.path.join(base, 'scripts'))
print(f'Installed xinput: {c} files')

# 3f. custom hud
c = merge_copy(os.path.join(u, 'custom hud', 'Install'), base, skip_names=['dinput8.dll'])
print(f'Installed custom hud: {c} files')

# 3g. NFS 2015 Speedo for Custom Hud mod -> scripts\CustomHUD\NFS15-C
nfs15_dst = os.path.join(base, 'scripts', 'CustomHUD', 'NFS15-C')
c = merge_copy(os.path.join(u, 'NFS 2015 Speedo for Custom Hud mod', 'NFS15-C'), nfs15_dst)
print(f'Installed NFS 2015 Speedo -> scripts\\CustomHUD\\NFS15-C: {c} files')

# 3h. hd reflections (Carbon only)
c = merge_copy(os.path.join(u, 'hd reflections', 'NFS HD Reflections', 'NFSCHDReflections', 'scripts'), os.path.join(base, 'scripts'))
print(f'Installed hd reflections: {c} files')

# 4. Configure .ini files
# 4a. CustomHud.ini -> HUDpath = CustomHUD\NFS15-C\
ch_ini = os.path.join(base, 'scripts', 'CustomHud.ini')
with open(ch_ini, 'r', encoding='utf-8', errors='replace') as f:
    txt = f.read()
print('\n--- CustomHud.ini BEFORE ---')
print(txt[:600])
new_txt, n = re.subn(r'(?im)^(\s*HUDpath\s*=\s*).*$', r'\1CustomHUD\\NFS15-C\\', txt)
with open(ch_ini, 'w', encoding='utf-8') as f:
    f.write(new_txt)
print(f'Updated CustomHud.ini HUDpath (matches={n})')

# 4b. NFSCExtraOptionsSettings.ini -> ShowAllCarsInFE = 0, ShowSpecialVinyls = 1
eo_ini = os.path.join(base, 'scripts', 'NFSCExtraOptionsSettings.ini')
with open(eo_ini, 'r', encoding='utf-8', errors='replace') as f:
    txt = f.read()
txt, n1 = re.subn(r'(?im)^(\s*ShowAllCarsInFE\s*=\s*)\S+', r'\g<1>0', txt)
txt, n2 = re.subn(r'(?im)^(\s*ShowSpecialVinyls\s*=\s*)\S+', r'\g<1>1', txt)
with open(eo_ini, 'w', encoding='utf-8') as f:
    f.write(txt)
print(f'Updated NFSCExtraOptionsSettings.ini: ShowAllCarsInFE=0 (m={n1}), ShowSpecialVinyls=1 (m={n2})')

# 4c. Verify WidescreenFix.ini
ws_ini = os.path.join(base, 'scripts', 'NFSCarbon.WidescreenFix.ini')
with open(ws_ini, 'r', encoding='utf-8', errors='replace') as f:
    for line in f:
        if any(k in line for k in ('ImproveGamepadSupport', 'SimRate', 'CrashFix')):
            print('WidescreenFix.ini:', line.strip())

# 5. Pre-stage Terzo Millennio ADDON into Shinanigons\_tools\Ed
terzo_addon = os.path.join(u, 'Lamborghini Terzo Millennio[+ADDON]', 'ADDON')
c_ed = merge_copy(os.path.join(terzo_addon, 'Config'), os.path.join(ed_dir, 'Config'))
c_ed += merge_copy(os.path.join(terzo_addon, 'Resources'), os.path.join(ed_dir, 'Resources'))
print(f'\nPre-staged Terzo Millennio ADDON Config/Resources into _tools\\Ed: {c_ed} files')
print('Ed.exe exists:', os.path.exists(os.path.join(ed_dir, 'Ed.exe')))

# 6. Check disk space
total, used, free = shutil.disk_usage('.')
print(f'\nDisk Free = {free/1e9:.2f} GB')
