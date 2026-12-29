import os, shutil, re, time

shina = r'<PROJECT_ROOT>\Shinanigons'
base = os.path.join(shina, 'BASE_NFSC')
dodi = os.path.join(shina, 'Shinanigons - Dodi')
cyber = os.path.join(shina, 'Shinanigons - Cyberpunk')
fin = r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered'
u = os.path.join(shina, '_unpacked')

# 1. Switch ALL builds to CustomHUD\NFS_HEAT\ (exact Screenshot #2 speedometer!)
for b in [base, cyber]:
    ch = os.path.join(b, 'scripts', 'CustomHud.ini')
    txt = open(ch, 'r', encoding='utf-8', errors='replace').read()
    txt = re.sub(r'(?im)^(\s*HUDpath\s*=\s*).*$', r'\1CustomHUD\\NFS_HEAT\\', txt)
    open(ch, 'w', encoding='utf-8').write(txt)
    print(f'Updated CustomHud.ini -> CustomHUD\\NFS_HEAT\\ in {os.path.basename(b)}')

# 2. Preserve existing Dodi save & XtendedInputMaps before fresh clone
tmp_save = os.path.join(shina, '_tmp_dodi_save')
tmp_maps = os.path.join(shina, '_tmp_dodi_maps')
if os.path.exists(tmp_save): shutil.rmtree(tmp_save)
if os.path.exists(tmp_maps): shutil.rmtree(tmp_maps)
if os.path.exists(os.path.join(dodi, 'save')):
    shutil.copytree(os.path.join(dodi, 'save'), tmp_save)
if os.path.exists(os.path.join(dodi, 'scripts', 'XtendedInputMaps')):
    shutil.copytree(os.path.join(dodi, 'scripts', 'XtendedInputMaps'), tmp_maps)

# 3. Wipe old Dodi and fresh-clone BASE_NFSC -> Shinanigons - Dodi
t0 = time.time()
print('Removing old Shinanigons - Dodi ...')
if os.path.exists(dodi):
    shutil.rmtree(dodi)
print('Cloning clean BASE_NFSC -> Shinanigons - Dodi ...')
shutil.copytree(base, dodi)
print(f'Cloned in {time.time()-t0:.1f}s')

# Restore user's save & XtendedInputMaps
if os.path.exists(tmp_save):
    dst_s = os.path.join(dodi, 'save')
    if os.path.exists(dst_s): shutil.rmtree(dst_s)
    shutil.move(tmp_save, dst_s)
if os.path.exists(tmp_maps):
    dst_m = os.path.join(dodi, 'scripts', 'XtendedInputMaps')
    if os.path.exists(dst_m): shutil.rmtree(dst_m)
    shutil.move(tmp_maps, dst_m)

# 4. Layer REAL Dodi Remaster visuals (STRICTLY READ-ONLY copy FROM finilized!)
print('Copying Dodi Remaster visuals (read-only from finilized) ...')
# 4a. HD World/Road/Building Stream (STREAML5RA.BUN)
shutil.copy2(os.path.join(fin, 'TRACKS', 'STREAML5RA.BUN'), os.path.join(dodi, 'TRACKS', 'STREAML5RA.BUN'))
print('  Copied TRACKS\\STREAML5RA.BUN (1.24 GB Dodi HD Palmont stream)')

# 4b. Xan1242 World Filters & Sky Shaders (mods\, IDI_SKY_FX, XNFSModFiles, XNFS-ShaderLoader-Carbon)
shutil.copytree(os.path.join(fin, 'mods'), os.path.join(dodi, 'mods'))
shutil.copy2(os.path.join(fin, 'IDI_SKY_FX'), os.path.join(dodi, 'IDI_SKY_FX'))
for fn in ['XNFSModFiles.asi', 'XNFSModFiles.ini', 'XNFS-ShaderLoader-Carbon.asi', 'NFSCHDReflections.ini']:
    shutil.copy2(os.path.join(fin, 'scripts', fn), os.path.join(dodi, 'scripts', fn))
print('  Copied mods\\ (WorldFiltersAndSky + SPHTSHADERS), IDI_SKY_FX, XNFSModFiles, XNFS-ShaderLoader-Carbon, NFSCHDReflections.ini')

# 4c. ReShade (d3d9.dll, d3d9.ini, RESHADE_V1/V2/DAYTIME.ini, reshade-shaders\)
shutil.copytree(os.path.join(fin, 'reshade-shaders'), os.path.join(dodi, 'reshade-shaders'))
for fn in ['d3d9.dll', 'd3d9.ini', 'RESHADE_V1.ini', 'RESHADE_V1_DAYTIME.ini', 'RESHADE_V2.ini']:
    shutil.copy2(os.path.join(fin, fn), os.path.join(dodi, fn))

# Fix IntermediateCachePath in d3d9.ini to valid local Temp & set FPSLimit=0 (uncapped / smooth on 165Hz)
d3d_ini = os.path.join(dodi, 'd3d9.ini')
dtxt = open(d3d_ini, 'r', encoding='utf-8', errors='replace').read()
dtxt = re.sub(r'(?im)^IntermediateCachePath=.*$', r'IntermediateCachePath=<USER_HOME>\\AppData\\Local\\Temp', dtxt)
dtxt = re.sub(r'(?im)^FPSLimit=.*$', 'FPSLimit=0', dtxt)
open(d3d_ini, 'w', encoding='utf-8').write(dtxt)
print('  Copied ReShade (d3d9.dll + presets + reshade-shaders\\) and fixed IntermediateCachePath')

# 4d. SCPhysics (drift physics!)
shutil.copy2(os.path.join(u, 'scphysics', 'SpeedCarbonPHYSHZ', 'SpeedCarbonPhys.asi'), os.path.join(dodi, 'scripts', 'SpeedCarbonPhys.asi'))
shutil.copy2(os.path.join(u, 'scphysics', 'SpeedCarbonPHYSHZ', 'SpeedCarbonPhys.ini'), os.path.join(dodi, 'scripts', 'SpeedCarbonPhys.ini'))
print('  Copied SCPhysics (SpeedCarbonPhys.asi + .ini)')

# 5. Verify Dodi scripts, CustomHud.ini, and free disk space
print('\n=== VERIFICATION ===')
for b in [base, cyber, dodi]:
    ch = os.path.join(b, 'scripts', 'CustomHud.ini')
    hp = [l.strip() for l in open(ch) if l.strip().startswith('HUDpath')][0]
    print(f'  {os.path.basename(b)}: {hp}')
asis = sorted(f for f in os.listdir(os.path.join(dodi, 'scripts')) if f.lower().endswith('.asi'))
print(f'  Dodi .asi ({len(asis)}): {asis}')
total, used, free = shutil.disk_usage('.')
print(f'  Disk Free = {free/1e9:.2f} GB')
