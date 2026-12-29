import os, struct, glob
from PIL import Image, ImageDraw

# Check ALL remaining textures in DodiRemastered\TEXTURES.BIN that have alpha < 250 OR pink pixels!
DODI_TPK = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN"
# Wait: we can check ALL 274 files in tpf_v1_extracted OR export all ORG_/VGT_/FLW_ from DodiRemastered via AuditBug!
# Even faster: check all 274 files in scratch\tpf_v1_extracted for pink leaves OR non-zero corner/box alpha!
v1_dir = r"<SCRATCH_DIR>\tpf_v1_extracted"
pinks = []
for fp in sorted(glob.glob(os.path.join(v1_dir, "*.*"))):
    if fp.lower().endswith(('.txt', '.def')): continue
    try:
        im = Image.open(fp).convert("RGBA")
        sm = im.resize((32, 32))
        px = list(sm.get_flattened_data()) if hasattr(sm, "get_flattened_data") else list(sm.getdata())
        # pink-ish pixels with alpha > 50 (R > G+25 and R > 120 and B > 90)
        pink_cnt = sum(1 for r,g,b,a in px if a > 40 and r > g + 22 and r > 110 and b > 80)
        a_faint = sum(1 for r,g,b,a in px if 1 <= a <= 25)
        a_zero  = sum(1 for r,g,b,a in px if a == 0)
        if pink_cnt > 30 or (a_zero > 50 and a_faint > 30):
            pinks.append((os.path.basename(fp), im.size, pink_cnt, a_zero, a_faint))
    except Exception:
        pass

print(f"Found {len(pinks)} pink or faint-alpha-box textures in TPF v1:")
for fn, sz, pc, az, af in pinks:
    print(f"  {fn:22s} {sz[0]:4d}x{sz[1]:<4d} pink={pc:4d} a0={az:4d} faint1..25={af:4d}")
