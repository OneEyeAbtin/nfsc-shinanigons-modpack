import os, struct, io
from PIL import Image

raw_stream = r"<PROJECT_ROOT>\raw\Need for Speed Carbon\TRACKS\STREAML5RA.BUN"
out_dir = r"<SCRATCH_DIR>\vanilla_check"
os.makedirs(out_dir, exist_ok=True)

want = {
    "ARC_CONCRETE_YELLOWCURB_01_D",
    "ARC_CONCRETE_PAVEMENT_01_D",
    "TRN_CONCRETEHORIZCUT_BYBL_01_D",
    "TRN_CDCONCHORIZCUT_BYBL_01_D",
    "TRN_SIDEWALK_CLEAN_01_D",
    "TRN_SIDEWALKB_01_D",
    "TRN_TILE_SANTAFE_01_D",
    "TRN_PAVA_CLEAN_01_D",
    "TRN_CDCONC_WLSHOULDER_01_D",
    "TRN_CDCONC_WLSHOULDER_02_D",
    "TRN_PAVC_YL_01_D",
}

data = open(raw_stream, 'rb').read()
n = len(data)
got = set()
pos = 0
while len(got) < len(want):
    t4 = data.find(b'\x04\x00\x31\x33', pos)
    if t4 == -1: break
    t4_sz = struct.unpack_from('<I', data, t4 + 4)[0]
    if t4_sz < 92 or t4_sz > 500000 or t4 + 8 + t4_sz > n:
        pos = t4 + 4
        continue
    t2 = data.find(b'\x02\x00\x32\x33', t4 + 8 + t4_sz, min(n, t4 + 8 + t4_sz + 100000))
    if t2 == -1:
        pos = t4 + 4
        continue
    t2_sz = struct.unpack_from('<I', data, t2 + 4)[0]
    p_start = t2 + 8
    while p_start < t2 + 8 + min(t2_sz, 256) and data[p_start:p_start+4] == b'\x11\x11\x11\x11':
        p_start += 4
    cur = t4 + 8
    end4 = t4 + 8 + t4_sz
    while cur + 92 <= end4:
        nlen = data[cur + 88]
        if nlen == 0 or cur + 89 + nlen > end4:
            break
        name = data[cur + 89 : cur + 89 + nlen].split(b'\x00', 1)[0].decode('ascii', errors='ignore')
        if name in want and name not in got:
            doff = struct.unpack_from('<I', data, cur + 20)[0]
            m0   = struct.unpack_from('<I', data, cur + 36)[0]
            w    = struct.unpack_from('<H', data, cur + 40)[0]
            h    = struct.unpack_from('<H', data, cur + 42)[0]
            fourcc = b'DXT5' if m0 >= w*h else b'DXT1'
            hdr = bytearray(128)
            hdr[0:4] = b'DDS '
            struct.pack_into('<7I', hdr, 4, 124, 0x81007, h, w, m0, 0, 1)
            struct.pack_into('<II4s5I', hdr, 76, 32, 4, fourcc, 0, 0, 0, 0, 0)
            struct.pack_into('<I', hdr, 108, 0x1000)
            dds = bytes(hdr) + data[p_start + doff : p_start + doff + m0]
            im = Image.open(io.BytesIO(dds)).convert('RGBA')
            im.save(os.path.join(out_dir, f"{name}.png"))
            a = im.getchannel('A')
            amin, amax = a.getextrema()
            amean = sum(a.get_flattened_data() if hasattr(a,'get_flattened_data') else a.getdata())/(w*h)
            print(f"  Exported {name:34s} {w}x{h} {fourcc.decode()} alpha=({amin}..{amax}, avg={amean:.1f})")
            got.add(name)
        cur += 89 + nlen
    pos = t2 + 8 + t2_sz

# Make a contact sheet of these vanilla textures!
import math
from PIL import ImageDraw
imgs = sorted(got)
cols = 4
tw, th = 240, 150
rows = math.ceil(len(imgs)/cols)
sheet = Image.new('RGB', (cols*tw, rows*th), (20,20,20))
draw = ImageDraw.Draw(sheet)
for i, nm in enumerate(imgs):
    r, c = divmod(i, cols)
    im = Image.open(os.path.join(out_dir, f"{nm}.png")).convert('RGB')
    if im.height > im.width:
        im = im.transpose(Image.ROTATE_90)
    im = im.resize((tw-8, th-24), Image.LANCZOS)
    sheet.paste(im, (c*tw+4, r*th+20))
    draw.text((c*tw+4, r*th+4), nm[:32], fill=(255,255,150))
sheet.save(os.path.join(out_dir, "vanilla_ref.jpg"), quality=90)
print("Saved vanilla_ref.jpg")
