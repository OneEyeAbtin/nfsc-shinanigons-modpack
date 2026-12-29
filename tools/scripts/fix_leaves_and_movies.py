import os, io, struct, glob, shutil
from PIL import Image

SRC_DIR = r"<SCRATCH_DIR>\leaves_dodi"
OUT_DIR = r"<SCRATCH_DIR>\leaves_clean_dds"
os.makedirs(OUT_DIR, exist_ok=True)

# Clean all alpha-cutout foliage textures (leave opaque trunks/boxhedge untouched)
SKIP = {"ORG_BARK_SPRING_01_D", "ORG_BUSH_BOXHEDGE02_D", "ORG_TREE_COTTONWOODTRUNK_01_D", "ORG_TREE_EUCALYPTUSTRUNK_01_D"}
# Don't zero left/right/bottom border on tiled treelines & hedges
TILED_HORIZ = {"ORG_TREELINE_SPRING_01_D", "ORG_TREELINE_SPRING_02_D", "ORG_HEDGE_01_D", "ORG_HEDGE_TALL_01_D"}

def clean_foliage(im, name):
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    # Hard alpha cleanup: anything < 95 -> exact 0 (eliminates ALL faint translucent boxes & halos!)
    # Smooth short ramp 95..145 -> 0..255, >=145 -> 255
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 95:
                px[x, y] = (0, 0, 0, 0)
            elif a >= 145:
                px[x, y] = (r, g, b, 255)
            else:
                na = int((a - 95) * 255 / 50)
                px[x, y] = (r, g, b, na)
    # Zero 2-px transparent border on non-tiled cards so edge UVs never draw a quad outline
    if name.upper() not in TILED_HORIZ:
        for y in range(h):
            for x in (0, 1, w-2, w-1):
                px[x, y] = (0, 0, 0, 0)
        for x in range(w):
            for y in (0, 1, h-2, h-1):
                px[x, y] = (0, 0, 0, 0)
    else:
        # For treelines/hedges, zero top 2 rows only so sky top edge never bleeds
        for x in range(w):
            for y in (0, 1):
                px[x, y] = (0, 0, 0, 0)
    return im

def save_dxt5_clean_mips(im, out_path):
    w, h = im.size
    mips = []
    cw, ch = w, h
    cur = im
    while True:
        # Clamp tiny mipmap alpha bleed (< 64 -> 0) on every mip level so distant trees NEVER get boxes!
        if cw < w or ch < h:
            r, g, b, a = cur.split()
            a = a.point(lambda v: 0 if v < 64 else (255 if v > 160 else v))
            cur = Image.merge("RGBA", (r, g, b, a))
        buf = io.BytesIO()
        cur.save(buf, format="DDS", pixel_format="DXT5")
        mips.append(buf.getvalue()[128:])
        if cw == 1 and ch == 1:
            break
        cw = max(1, cw >> 1)
        ch = max(1, ch >> 1)
        cur = im.resize((cw, ch), Image.Resampling.LANCZOS)
    flags = 0x1 | 0x2 | 0x4 | 0x1000 | 0x20000 | 0x80000
    hdr = bytearray(128)
    hdr[0:4] = b'DDS '
    struct.pack_into('<7I', hdr, 4, 124, flags, h, w, len(mips[0]), 0, len(mips))
    struct.pack_into('<II4s5I', hdr, 76, 32, 4, b'DXT5', 0, 0, 0, 0, 0)
    struct.pack_into('<I', hdr, 108, 0x401008)
    with open(out_path, 'wb') as f:
        f.write(hdr)
        for m in mips:
            f.write(m)

cleaned = 0
for fp in sorted(glob.glob(os.path.join(SRC_DIR, "*.dds"))):
    bn = os.path.basename(fp)[:-4]
    if not bn.upper().startswith(("ORG_", "TUNER_")) or bn.upper() in SKIP:
        continue
    im = Image.open(fp)
    im_c = clean_foliage(im, bn)
    save_dxt5_clean_mips(im_c, os.path.join(OUT_DIR, bn + ".dds"))
    cleaned += 1
    print(f"  Cleaned {bn:38s} {im.size[0]}x{im.size[1]}")
print(f"Cleaned {cleaned} foliage textures -> {OUT_DIR}")

# Copy high-bitrate English .vp6 cutscenes from FIN\MOVIES -> BOTH Dodi & Cyberpunk!
FIN_MOV = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\MOVIES"
for label, dst_root in [
    ("Dodi",      r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\MOVIES"),
    ("Cyberpunk", r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk\MOVIES"),
]:
    copied = 0
    for fn in sorted(os.listdir(FIN_MOV)):
        if fn.lower().endswith(".vp6") and "english" in fn.lower():
            src = os.path.join(FIN_MOV, fn)
            dst = os.path.join(dst_root, fn)
            if not os.path.exists(dst) or os.path.getsize(src) != os.path.getsize(dst):
                shutil.copy2(src, dst)
                copied += 1
    print(f"Copied {copied} high-bitrate English cutscenes from finilized\\MOVIES -> {label}\\MOVIES")

tot, used, free = shutil.disk_usage(".")
print(f"Disk Free after cutscenes = {free/1e9:.2f} GB")
