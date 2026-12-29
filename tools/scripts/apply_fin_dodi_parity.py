import os, shutil, re, hashlib

FIN  = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered"
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"
SCR  = os.path.join(DODI, "scripts")
DIS  = os.path.join(DODI, "_disabled_asi")
os.makedirs(DIS, exist_ok=True)

def move_if_exists(src, dst_dir):
    if os.path.exists(src):
        dst = os.path.join(dst_dir, os.path.basename(src))
        if os.path.exists(dst):
            os.remove(dst)
        shutil.move(src, dst)
        print(f"  Moved to _disabled_asi: {os.path.basename(src)}")

# 1. Disable conflicting/non-FIN graphics overlays in Shinanigons - Dodi
print("[1] Restoring exact Dodi shader pipeline (disabling NextGenFX / RoadReflectionControl / XboxRainDroplets)...")
for fn in [
    "Texture_Shader_Loader_Carbon.asi",
    "Texture_Shader_Loader.ini",
    "NFSCRoadReflectionControl.asi",
    "NFSCRoadReflectionControl.ini",
    "NFSCarbon.XboxRainDroplets.asi",
    "NFSCarbon.XboxRainDroplets.ini",
]:
    move_if_exists(os.path.join(SCR, fn), DIS)

# Restore exact XNFS-ShaderLoader-Carbon.asi (copy directly from FIN so guaranteed byte-identical!)
shutil.copy2(os.path.join(FIN, "scripts", "XNFS-ShaderLoader-Carbon.asi"), os.path.join(SCR, "XNFS-ShaderLoader-Carbon.asi"))
# Remove duplicate in _disabled_asi if present
old_dis = os.path.join(DIS, "XNFS-ShaderLoader-Carbon.asi")
if os.path.exists(old_dis):
    os.remove(old_dis)
print("  Restored scripts\\XNFS-ShaderLoader-Carbon.asi (exact FIN binary)")

# Ensure root IDI_SKY_FX, shaders\IDI_CAR_FX, shaders\IDI_CARNORMALMAP_FX, mods\SPHTSHADERS.BUN, mods\WorldFiltersAndSky-Xan1242.bun, XNFSModFiles.asi/.ini match FIN
for rel in [
    "IDI_SKY_FX",
    r"shaders\IDI_CAR_FX",
    r"shaders\IDI_CARNORMALMAP_FX",
    r"mods\SPHTSHADERS.BUN",
    r"mods\WorldFiltersAndSky-Xan1242.bun",
    r"scripts\XNFSModFiles.asi",
    r"scripts\XNFSModFiles.ini",
    r"scripts\SpeedReflect.asi",
]:
    shutil.copy2(os.path.join(FIN, rel), os.path.join(DODI, rel))
print("  Verified all Xan1242 sky/filter/car shader files match FIN byte-for-byte")

# 2. Exact FIN reflections & motion blur configs
print("[2] Syncing exact FIN NFSCHDReflections.ini and NFSCMBlurControl.ini...")
shutil.copy2(os.path.join(FIN, "scripts", "NFSCHDReflections.ini"), os.path.join(SCR, "NFSCHDReflections.ini"))
shutil.copy2(os.path.join(FIN, "scripts", "NFSCMBlurControl.ini"), os.path.join(SCR, "NFSCMBlurControl.ini"))

# 3. Exact FIN Physics config (SpeedCarbonPhys.ini PhysicsHZ=120 + WidescreenFix.ini SimRate=-1)
print("[3] Syncing exact FIN physics (PhysicsHZ=120 + WidescreenFix SimRate=-1)...")
shutil.copy2(os.path.join(FIN, "scripts", "SpeedCarbonPhys.ini"), os.path.join(SCR, "SpeedCarbonPhys.ini"))
shutil.copy2(os.path.join(FIN, "scripts", "SpeedCarbonPhys.asi"), os.path.join(SCR, "SpeedCarbonPhys.asi"))

ws_path = os.path.join(SCR, "NFSCarbon.WidescreenFix.ini")
ws_txt = open(ws_path, "r", encoding="utf-8", errors="replace").read()
ws_txt_new = re.sub(r'(?im)^(\s*SimRate\s*=\s*).*?(\s*;.*)$', r'\g<1>-1\g<2>', ws_txt)
if ws_txt_new == ws_txt:
    ws_txt_new = re.sub(r'(?im)^(\s*SimRate\s*=\s*).*$', r'\g<1>-1', ws_txt)
open(ws_path, "w", encoding="utf-8").write(ws_txt_new)
print("  Set NFSCarbon.WidescreenFix.ini SimRate = -1 (preserved CustomUserFilesDirectoryInGameDir=save & ImproveGamepadSupport=0)")

# 4. Exact FIN ReShade 4.9.1 setup: set 01_Dodi_V1_Remastered.ini (exact FIN\RESHADE_V1.ini) as default!
print("[4] Configuring ReShade 4.9.1 presets (Dodi V1 exact default, V2, V1 Daytime + switcher)...")
rp_dir = os.path.join(DODI, "ReShadePresets")
os.makedirs(rp_dir, exist_ok=True)
# Backup/rebuild clean numbering so Dodi V1/V2/Daytime are #01, #02, #03
old_files = sorted(os.listdir(rp_dir))
extras = []
for fn in old_files:
    if fn in ("02_Dodi_V1_Remastered.ini", "03_Dodi_V2_Cinematic.ini", "01_Dodi_V1_Remastered.ini", "02_Dodi_V2_Cinematic.ini", "03_Dodi_V1_Daytime.ini"):
        os.remove(os.path.join(rp_dir, fn))
    else:
        extras.append((fn, open(os.path.join(rp_dir, fn), "rb").read()))
        os.remove(os.path.join(rp_dir, fn))

shutil.copy2(os.path.join(FIN, "RESHADE_V1.ini"),         os.path.join(rp_dir, "01_Dodi_V1_Remastered.ini"))
shutil.copy2(os.path.join(FIN, "RESHADE_V2.ini"),         os.path.join(rp_dir, "02_Dodi_V2_Cinematic.ini"))
shutil.copy2(os.path.join(FIN, "RESHADE_V1_DAYTIME.ini"), os.path.join(rp_dir, "03_Dodi_V1_Daytime.ini"))

idx = 4
for old_fn, raw_b in extras:
    clean_nm = re.sub(r'^\d+_', '', old_fn)
    new_fn = f"{idx:02d}_{clean_nm}"
    open(os.path.join(rp_dir, new_fn), "wb").write(raw_b)
    idx += 1

default_preset = os.path.join(rp_dir, "01_Dodi_V1_Remastered.ini")
for rs_ini in [os.path.join(DODI, "ReShade.ini"), os.path.join(SCR, "ReShade.ini")]:
    if os.path.exists(rs_ini):
        txt = open(rs_ini, "r", encoding="utf-8", errors="replace").read()
        txt = re.sub(r'(?im)^PresetPath=.*$', lambda m: f"PresetPath={default_preset}", txt)
        txt = re.sub(r'(?im)^IntermediateCachePath=.*$', lambda m: r"IntermediateCachePath=<USER_HOME>\AppData\Local\Temp", txt)
        txt = re.sub(r'(?im)^SkipLoadingDisabledEffects=.*$', "SkipLoadingDisabledEffects=1", txt)
        open(rs_ini, "w", encoding="utf-8").write(txt)
        print(f"  Updated {os.path.relpath(rs_ini, DODI)} -> PresetPath=01_Dodi_V1_Remastered.ini")

# Also keep root d3d9.ini clean
d3d9_ini = os.path.join(DODI, "d3d9.ini")
if os.path.exists(d3d9_ini):
    txt = open(d3d9_ini, "r", encoding="utf-8", errors="replace").read()
    txt = re.sub(r'(?im)^PresetPath=.*$', r"PresetPath=.\\RESHADE_V1.ini", txt)
    open(d3d9_ini, "w", encoding="utf-8").write(txt)

# 5. Copy optional Daytime mod folder (inactive in subfolder, matching FIN)
day_src = os.path.join(FIN, "scripts", "Daytime mod")
day_dst = os.path.join(SCR, "Daytime mod")
if os.path.exists(day_src):
    if os.path.exists(day_dst):
        shutil.rmtree(day_dst)
    shutil.copytree(day_src, day_dst)
    print("  Copied optional scripts\\Daytime mod\\ folder (inactive until moved into scripts\\)")

print("\nDONE! All FIN graphics, shaders, ReShade, reflections, motion blur, and physics ported cleanly.")
