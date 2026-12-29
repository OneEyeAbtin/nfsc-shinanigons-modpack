import os, shutil, struct, re

SCR  = r"<SCRATCH_DIR>\new_mods_batch"
RDX  = os.path.join(SCR, r"redux\Need for Speed Carbon REDUX 2.1.3 - Main - ModdedFiles")
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"
CYB  = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk"

CARS5 = ["3000GT4", "FC", "GTR12", "S2000", "SILVIAS14"]

# 1. Verify GEOMETRY.BIN & TEXTURES.BIN integrity of all 5 Redux cars (check JDLZ csz <= rsz & 0xB3320000!)
print("=== INTEGRITY CHECK ON 5 REDUX CARS ===")
for car in CARS5:
    cdir = os.path.join(RDX, "CARS", car)
    for fn in sorted(os.listdir(cdir)):
        fp = os.path.join(cdir, fn)
        b = open(fp, "rb").read()
        top_id = struct.unpack_from("<I", b, 0)[0]
        # Check for any JDLZ blocks with csz > rsz
        bad_lz = 0
        pos = 0
        while True:
            i = b.find(b"JDLZ", pos)
            if i == -1: break
            if i + 16 <= len(b):
                rsz, csz = struct.unpack_from("<II", b, i + 8)
                if csz > rsz and rsz > 0 and csz < 50_000_000:
                    bad_lz += 1
            pos = i + 4
        print(f"  {car:10s}/{fn:14s} {len(b)/1e6:6.2f} MB  top=0x{top_id:08X}  bad_jdlz={bad_lz}")

# 2. Copy 5 cars + missing SOUND\ENGINE files into BOTH Dodi and Cyberpunk
for lbl, root in [("Dodi", DODI), ("Cyberpunk", CYB)]:
    for car in CARS5:
        src = os.path.join(RDX, "CARS", car)
        dst = os.path.join(root, "CARS", car)
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
    # Copy missing engine sound files (.gin & .abk) without overwriting existing ones
    snd_src = os.path.join(RDX, r"SOUND\ENGINE")
    snd_dst = os.path.join(root, r"SOUND\ENGINE")
    added_snd = 0
    for dp, _, fns in os.walk(snd_src):
        rel_dp = os.path.relpath(dp, snd_src)
        out_dp = os.path.join(snd_dst, rel_dp) if rel_dp != "." else snd_dst
        os.makedirs(out_dp, exist_ok=True)
        for fn in fns:
            t_fp = os.path.join(out_dp, fn)
            if not os.path.exists(t_fp):
                shutil.copy2(os.path.join(dp, fn), t_fp)
                added_snd += 1
    print(f"[{lbl}] Copied 5 car folders + {added_snd} missing Redux engine sound files.")

# 3. Check ALL constants in Redux IDI_WORLD_FX & IDI_WORLDREFLECT_FX & IDI_GLASSREFLECTSHADER_FX & IDI_WATERSHADER_FX
print("\n=== REDUX SHADER CONSTANTS CHECK ===")
CRE = re.compile(rb'[a-z]{2}[A-Z][A-Za-z0-9_]{2,35}')
for fn in ["IDI_WORLD_FX", "IDI_WORLDREFLECT_FX", "IDI_GLASSREFLECTSHADER_FX", "IDI_WATERSHADER_FX", "IDI_CAR_FX"]:
    b = open(os.path.join(RDX, "SHADERS", fn), "rb").read()
    cs = sorted(set(m.group().decode() for m in CRE.finditer(b)))
    print(f"  {fn:28s}: {cs}")
