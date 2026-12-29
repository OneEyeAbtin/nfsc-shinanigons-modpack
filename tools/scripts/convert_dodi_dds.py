import os, io, glob, struct
from PIL import Image

MANIFEST = r'<SCRATCH_DIR>\dodi_tpk_dump\manifest.tsv'
SRC_DDS  = r'<SCRATCH_DIR>\tpf_v1_dds'
SRC_ORIG = r'<SCRATCH_DIR>\tpf_v1_extracted'
OUT_DIR  = r'<SCRATCH_DIR>\dodi_tpk_fixed_dds'
os.makedirs(OUT_DIR, exist_ok=True)

# Map stem (e.g. 0X01277095) -> original extracted file (.png / .bmp / .dds / .tga)
orig_by_stem = {}
for p in glob.glob(os.path.join(SRC_ORIG, '*.*')):
    stem = os.path.splitext(os.path.basename(p))[0].upper()
    orig_by_stem[stem] = p

by_head = {}
for p in glob.glob(os.path.join(SRC_DDS, '*.dds')):
    b = open(p, 'rb').read(256)
    if b[:4] != b'DDS ': continue
    for off in (128, 132):
        if len(b) >= off + 64:
            k = b[off:off+64].hex().upper()
            by_head.setdefault(k, []).append(p)

def nearest_pow2(v):
    if v <= 1: return 1
    p = 1
    while p < v: p <<= 1
    lo = p >> 1
    res = lo if (v - lo) < (p - v) else p
    return min(res, 2048)

def save_mipmapped_dds(im, out_path):
    im = im.convert('RGBA')
    w, h = nearest_pow2(im.width), nearest_pow2(im.height)
    if (w, h) != im.size:
        im = im.resize((w, h), Image.Resampling.LANCZOS)
    amin, amax = im.getchannel('A').getextrema()
    use_dxt5 = (amin < 250)
    pf = 'DXT5' if use_dxt5 else 'DXT1'
    fourcc = b'DXT5' if use_dxt5 else b'DXT1'

    mips = []
    cw, ch = w, h
    cur = im
    while True:
        buf = io.BytesIO()
        cur.save(buf, format='DDS', pixel_format=pf)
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
    struct.pack_into('<II4s5I', hdr, 76, 32, 4, fourcc, 0, 0, 0, 0, 0)
    struct.pack_into('<I', hdr, 108, 0x401008)

    with open(out_path, 'wb') as f:
        f.write(hdr)
        for m in mips:
            f.write(m)
    return w, h, pf, len(mips)

remove_set = {
    'PC_X', 'SHAPE_INGAME', 'UVESVIGNETTE',
    'CAMO_TYPE_01', 'CAMO_TYPE_09', 'XCAMOTILE1',
    'DAMAGE0', 'WINDOW_DAMAGE0', 'HEADLIGHTCLIP', 'HEADLIGHT_XENON',
    'TIRE_BACK', 'TIRE_STYLE01_N', 'CARBOTTOM', 'MAIN_CAMERO_TIRE', 'MUSCLE_CAMERO_TIRE', 'CARBONFIBRE'
}

converted = 0
skipped_clean = 0
unmatched = []
errors = []
for line in open(MANIFEST, 'r', encoding='utf-8'):
    name, w, h, fmt, mips, dlen, hex_head = line.strip().split('\t')
    if name.upper() in remove_set:
        continue
    w, h, mips = int(w), int(h), int(mips)
    p2 = ((w & (w - 1)) == 0) and ((h & (h - 1)) == 0)
    need_fix = (not p2) or ('32BIT' in fmt) or (mips <= 1)
    if not need_fix:
        skipped_clean += 1
        continue
    cands = by_head.get(hex_head, [])
    if not cands:
        unmatched.append((name, w, h, fmt, mips))
        continue
    chosen = cands[0]
    for c in cands:
        b = open(c, 'rb').read(20)
        ch, cw = struct.unpack_from('<II', b, 12)
        if cw == w and ch == h:
            chosen = c; break
    stem = os.path.splitext(os.path.basename(chosen))[0].upper()
    real_src = orig_by_stem.get(stem, chosen)
    try:
        im = Image.open(real_src)
        save_mipmapped_dds(im, os.path.join(OUT_DIR, name + '.dds'))
        converted += 1
    except Exception as e:
        errors.append((name, os.path.basename(real_src), str(e)))

print(f'Converted={converted}, KeptClean={skipped_clean}, Unmatched={len(unmatched)}, Errors={len(errors)}')
for u in unmatched[:10]: print('  UNMATCHED:', u)
for er in errors[:10]: print('  ERR:', er)
