import os, struct, zlib
from PIL import Image, ImageDraw

raw = open(r"<PROJECT_ROOT>\raw\Need for Speed Carbon\TRACKS\STREAML5RA.BUN", "rb").read()
want = {0x85B9D5D8, 0xDB5BBEA7, 0x42FF71C6, 0xB4370111, 0x0C4766AB, 0x0BDB1469}
pos = 0
nn = len(raw)
hits = {}
while True:
    t4 = raw.find(b'\x04\x00\x31\x33', pos)
    if t4 == -1: break
    t4_sz = struct.unpack_from('<I', raw, t4+4)[0]
    if 92 <= t4_sz <= 500000 and t4+8+t4_sz <= nn:
        t2 = raw.find(b'\x02\x00\x32\x33', t4+8+t4_sz, min(nn, t4+8+t4_sz+100000))
        if t2 != -1:
            t2_sz = struct.unpack_from('<I', raw, t2+4)[0]
            p_start = t2 + 8
            while p_start < t2 + 8 + min(t2_sz, 256) and raw[p_start:p_start+4] == b'\x11\x11\x11\x11':
                p_start += 4
            cur = t4 + 8
            end4 = t4 + 8 + t4_sz
            while cur + 92 <= end4:
                nlen = raw[cur+88]
                if nlen == 0 or cur+89+nlen > end4: break
                nm = raw[cur+89:cur+89+nlen].split(b'\x00', 1)[0].decode('ascii', errors='ignore')
                doff = struct.unpack_from('<I', raw, cur+20)[0]
                m0   = struct.unpack_from('<I', raw, cur+36)[0]
                if m0 > 0 and p_start+doff+m0 <= t2+8+t2_sz:
                    c = (~zlib.crc32(raw[p_start+doff:p_start+doff+m0])) & 0xFFFFFFFF
                    if c in want:
                        hits.setdefault(c, set()).add(nm)
                cur += 89 + nlen
            pos = t2 + 8 + t2_sz
            continue
    pos = t4 + 4

for h in sorted(want):
    print(f"  0x{h:08X} -> {sorted(hits.get(h, []))}")

# Preview 0x85B9D5D8 and 0xDB5BBEA7 (RGB | Alpha | Any a>0)
v1_dir = r"<SCRATCH_DIR>\tpf_v1_extracted"
sheet = Image.new("RGB", (600, 420), (20,20,20))
draw = ImageDraw.Draw(sheet)
for i, fn in enumerate(["0X85B9D5D8.dds", "0XDB5BBEA7.dds"]):
    im = Image.open(os.path.join(v1_dir, fn)).convert("RGBA")
    rgb = im.convert("RGB").resize((190, 180), Image.LANCZOS)
    alp = im.getchannel("A").resize((190, 180), Image.LANCZOS).convert("RGB")
    a_raw = im.getchannel("A")
    px = list(a_raw.get_flattened_data()) if hasattr(a_raw, "get_flattened_data") else list(a_raw.getdata())
    print(f"  {fn}: corners={[im.getpixel((0,0))[3], im.getpixel((im.width-1,0))[3], im.getpixel((0,im.height-1))[3], im.getpixel((im.width-1,im.height-1))[3]]} minA={min(px)} count(1..40)={sum(1 for v in px if 1<=v<=40)}")
    boost = a_raw.point(lambda v: 255 if v > 0 else 0).resize((190, 180), Image.NEAREST)
    boost_rgb = Image.merge("RGB", (boost, Image.new("L", boost.size, 0), boost))
    y = i*210
    sheet.paste(rgb, (5, y+22))
    sheet.paste(alp, (205, y+22))
    sheet.paste(boost_rgb, (405, y+22))
    draw.text((5, y+4), f"{fn} -> {sorted(hits.get(int(fn[:-4],16), []))}", fill=(255,200,255))
out = r"<SCRATCH_DIR>\pink_leaves_check.jpg"
sheet.save(out, quality=90)
print("Saved", out)
