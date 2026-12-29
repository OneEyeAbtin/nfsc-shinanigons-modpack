import os, glob, struct, math, zipfile, io
from PIL import Image, ImageDraw

# 1. Inspect ALL exported dodi_road_all_dds
dds_dir = r"<SCRATCH_DIR>\dodi_road_all_dds"
files = sorted(glob.glob(os.path.join(dds_dir, "*.dds")))
print(f"Exported _D road/terrain DDS count: {len(files)}")

# Separate asphalt/road/sidewalk/curb/median/cobble/parking/int
targets = []
for fp in files:
    bn = os.path.basename(fp)[:-4]
    bu = bn.upper()
    if any(k in bu for k in ('PAV', 'CONC', 'SIDEWALK', 'MEDIAN', 'COBBLE', 'BRICK', 'ROAD', 'DRIFT')):
        im = Image.open(fp).convert('RGBA')
        # compute mean RGB and mean A
        small = im.resize((64, 64))
        px = list(small.getdata())
        mr = sum(p[0] for p in px)/len(px)
        mg = sum(p[1] for p in px)/len(px)
        mb = sum(p[2] for p in px)/len(px)
        ma = sum(p[3] for p in px)/len(px)
        # Check dark/non-stripe pixels (brightness < 140) to separate asphalt base from yellow/white lines!
        dark = [p for p in px if (p[0]+p[1]+p[2])/3 < 120]
        if dark:
            dm = sum((p[0]+p[1]+p[2])/3 for p in dark)/len(dark)
        else:
            dm = (mr+mg+mb)/3
        targets.append((bn, im, (mr+mg+mb)/3, dm, ma, im.size))
        print(f"  {bn:40s} {im.size[0]:4d}x{im.size[1]:<4d} meanRGB={(mr+mg+mb)/3:5.1f} baseRGB={dm:5.1f} alpha={ma:5.1f}")

# Render contact sheet of ALL targets
cols = 6
tw, th = 220, 140
rows = math.ceil(len(targets) / cols)
sheet = Image.new('RGB', (cols*tw, rows*th), (20, 20, 20))
draw = ImageDraw.Draw(sheet)
for i, (bn, im, mrgb, dm, ma, sz) in enumerate(targets):
    r, c = divmod(i, cols)
    x, y = c*tw, r*th
    # rotate tall textures 90 deg so horizontal lanes show cleanly
    vis = im.convert('RGB')
    if vis.height > vis.width:
        vis = vis.transpose(Image.ROTATE_90)
    vis = vis.resize((tw-8, th-24), Image.LANCZOS)
    sheet.paste(vis, (x+4, y+20))
    lbl = f"{bn[:28]} b={dm:.0f}"
    draw.text((x+4, y+4), lbl, fill=(240, 240, 100) if dm > 32 else (140, 255, 160))

out_sheet = r"<SCRATCH_DIR>\road_all_sheet.jpg"
sheet.save(out_sheet, quality=88)
print(f"\nSaved {out_sheet} ({len(targets)} tiles)")

# 2. Check ApexTextures.tpf (v2) header & file count using TexMod XOR 0x3FA43FA4
v2_tpf = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\TEXTURES MOD\v2\ApexTextures.tpf"
with open(v2_tpf, 'rb') as f:
    raw = bytearray(f.read(64))
key = b'\xA4\x3F\xA4\x3F' # 0x3FA43FA4 little-endian -> A4 3F A4 3F? Let's test both byte orders
dec1 = bytes(raw[i] ^ key[i%4] for i in range(len(raw)))
key2 = b'\x3F\xA4\x3F\xA4'
dec2 = bytes(raw[i] ^ key2[i%4] for i in range(len(raw)))
print("v2 header dec1:", dec1[:16])
print("v2 header dec2:", dec2[:16])
