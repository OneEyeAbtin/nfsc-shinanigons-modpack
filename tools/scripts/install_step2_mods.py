import os, shutil

SCR  = r"<SCRATCH_DIR>\new_mods_batch"
RDX  = os.path.join(SCR, r"redux\Need for Speed Carbon REDUX 2.1.3 - Main - ModdedFiles")
LUT  = os.path.join(SCR, r"lut\NFSC LUT FILTER PACK\Binary\LUT")
GAR  = os.path.join(SCR, r"garages\NFS No Limits Garages Pack [C]")
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"
CYB  = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk"

for lbl, root in [("Dodi", DODI), ("Cyberpunk", CYB)]:
    print(f"\n=== Installing Step 2 mods into {lbl} ===")
    # 1. ZPatchCarbon.asi
    shutil.copy2(os.path.join(RDX, r"SCRIPTS\ZPatchCarbon.asi"), os.path.join(root, r"scripts\ZPatchCarbon.asi"))
    print("  [+] scripts\\ZPatchCarbon.asi")

    # 2. ExtendedCustomizationCars (add all new configs without overwriting existing customized ones)
    ecc_src = os.path.join(RDX, r"SCRIPTS\ExtendedCustomizationCars")
    ecc_dst = os.path.join(root, r"scripts\ExtendedCustomizationCars")
    os.makedirs(ecc_dst, exist_ok=True)
    added_ecc = 0
    for fn in sorted(os.listdir(ecc_src)):
        dst_fp = os.path.join(ecc_dst, fn)
        if not os.path.exists(dst_fp):
            shutil.copy2(os.path.join(ecc_src, fn), dst_fp)
            added_ecc += 1
    print(f"  [+] scripts\\ExtendedCustomizationCars\\ (+{added_ecc} new configs, total={len(os.listdir(ecc_dst))})")

    # 3. HD Maps & Minimap (TRACKS\L5RA\ — pure 2D map UI, zero world texture impact!)
    l5_src = os.path.join(RDX, r"TRACKS\L5RA")
    l5_dst = os.path.join(root, r"TRACKS\L5RA")
    os.makedirs(l5_dst, exist_ok=True)
    for fn in sorted(os.listdir(l5_src)):
        shutil.copy2(os.path.join(l5_src, fn), os.path.join(l5_dst, fn))
    print("  [+] TRACKS\\L5RA\\ (TRACKMAPS.BIN + MINI_MAP_CASINOTOWN_LOCKED/UNLOCKED.BIN)")

    # 4. NFS No Limits Garages Pack (FRONTEND\PLATFORMS\NFSNL.BIN + scripts\NFSCFELoader.ini)
    plat_dst = os.path.join(root, r"FRONTEND\PLATFORMS")
    os.makedirs(plat_dst, exist_ok=True)
    shutil.copy2(os.path.join(GAR, r"FRONTEND\PLATFORMS\NFSNL.BIN"), os.path.join(plat_dst, "NFSNL.BIN"))
    # Backup old NFSCFELoader.ini once
    fe_ini = os.path.join(root, r"scripts\NFSCFELoader.ini")
    if os.path.exists(fe_ini) and not os.path.exists(fe_ini + ".ug1_bak"):
        shutil.copy2(fe_ini, fe_ini + ".ug1_bak")
    shutil.copy2(os.path.join(GAR, r"scripts\NFSCFELoader.ini"), fe_ini)
    print("  [+] NFS No Limits Garages Pack (FRONTEND\\PLATFORMS\\NFSNL.BIN + NFSCFELoader.ini; UG1 backup kept)")

    # 5. NFSC LUT FILTER PACK (21 LUT .dds files into FX\TEXTURES\LUTs\ for live NextGenFX switching!)
    lut_dst = os.path.join(root, r"FX\TEXTURES\LUTs")
    os.makedirs(lut_dst, exist_ok=True)
    lut_cnt = 0
    for fn in sorted(os.listdir(LUT)):
        if fn.lower().endswith(".dds"):
            shutil.copy2(os.path.join(LUT, fn), os.path.join(lut_dst, fn))
            lut_cnt += 1
    print(f"  [+] FX\\TEXTURES\\LUTs\\ ({lut_cnt} LUT .dds filters)")

tot, used, free = shutil.disk_usage(".")
print(f"\nDisk Free = {free/1e9:.2f} GB")
