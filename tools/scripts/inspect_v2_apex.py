import os, zipfile, io, math
from PIL import Image, ImageDraw

v2_tpf = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\TEXTURES MOD\v2\ApexTextures.tpf"
out_dir = r"<SCRATCH_DIR>\tpf_v2_extracted"
os.makedirs(out_dir, exist_ok=True)

with open(v2_tpf, 'rb') as f:
    raw = bytearray(f.read())
key = b'\xA4\x3F' * (len(raw) // 2 + 1)
n = len(raw)
dec = (int.from_bytes(raw, 'little') ^ int.from_bytes(key[:n], 'little')).to_bytes(n, 'little')
zf = zipfile.ZipFile(io.BytesIO(dec))
pwd = b'\x73\x2A\x63\x7D\x5F\x0A\xA6\xBD\x7D\x65\x7E\x67\x61\x2A\x7F\x7F\x74\x61\x67\x5B\x60\x70\x45\x74\x5C\x22\x74\x5D\x6E\x6A\x73\x41\x77\x6E\x46\x47\x77\x49\x0C\x4B\x46\x6F'

tiles = []
for nm in sorted(zf.namelist()):
    data = zf.read(nm, pwd=pwd)
    out_fp = os.path.join(out_dir, os.path.basename(nm))
    with open(out_fp, 'wb') as out:
        out.write(data)
    if nm.lower().endswith('.dds'):
        try:
            im = Image.open(io.BytesIO(data)).convert('RGBA')
            sm = im.resize((32, 32))
            px = list(sm.get_flattened_data()) if hasattr(sm, 'get_flattened_data') else list(sm.getdata())
            mr = sum((p[0]+p[1]+p[2])/3 for p in px)/len(px)
            ma = sum(p[3] for p in px)/len(px)
            # detect normal map (blue dominant)
            mb = sum(p[2] for p in px)/len(px)
            mrg = sum((p[0]+p[1])/2 for p in px)/len(px)
            is_norm = (mb > 180 and abs(mrg - 128) < 35)
            tiles.append((os.path.basename(nm), im, im.size, mr, ma, is_norm))
        except Exception as e:
            print("err", nm, e)

print(f"Extracted {len(tiles)} DDS files from ApexTextures.tpf (v2):")
diffuse_tiles = [t for t in tiles if not t[5]]
norm_tiles = [t for t in tiles if t[5]]
print(f"  Diffuse: {len(diffuse_tiles)}, Normal: {len(norm_tiles)}")
for fn, im, sz, mr, ma, is_n in diffuse_tiles:
    print(f"  [DIFF] {fn:26s} {sz[0]:4d}x{sz[1]:<4d} meanRGB={mr:5.1f} meanA={ma:5.1f}")

cols = 5
tw, th = 220, 140
rows = math.ceil(len(diffuse_tiles) / cols)
sheet = Image.new('RGB', (cols*tw, rows*th), (20, 20, 20))
draw = ImageDraw.Draw(sheet)
for i, (fn, im, sz, mr, ma, _) in enumerate(diffuse_tiles):
    r, c = divmod(i, cols)
    x, y = c*tw, r*th
    vis = im.convert('RGB')
    if vis.height > vis.width:
        vis = vis.transpose(Image.ROTATE_90)
    vis = vis.resize((tw-8, th-24), Image.LANCZOS)
    sheet.paste(vis, (x+4, y+20))
    draw.text((x+4, y+4), f"{fn[9:19]} {sz[0]}x{sz[1]} a={ma:.0f}", fill=(255, 255, 160))

out_s = r"<SCRATCH_DIR>\v2_apex_sheet.jpg"
sheet.save(out_s, quality=88)
print("Saved", out_s)
