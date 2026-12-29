import os, struct, re, glob
from PIL import Image

dodi_tpk = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN'
stream   = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\TRACKS\STREAML5RA.BUN'

def bhash(s):
    h = 0xFFFFFFFF
    for c in s.encode('ascii'): h = (h * 33 + c) & 0xFFFFFFFF
    return h

# 1. Read ALL (BinKey, Name) pairs from DodiRemastered\TEXTURES.BIN's 0x33310002 + 0x33310004!
dd = open(dodi_tpk, 'rb').read()
idx2 = dd.find(b'\x02\x00\x31\x33')
sz2  = struct.unpack_from('<I', dd, idx2+4)[0]
dodi_keys = set()
for o in range(idx2+8, idx2+8+sz2-7, 8):
    dodi_keys.add(struct.unpack_from('<I', dd, o)[0])
print(f'DodiRemastered BinKeys in 0x33310002: {len(dodi_keys)}')

# 2. Scan STREAML5RA.BUN for EVERY 0x33310004 entry (case-sensitive!) containing pav/conc/road/sidewalk/curb/median
#    and check if its EXACT stored BinKey in STREAML5RA (at name_off - 89 + 12 = name_off - 77!) is in dodi_keys!
sd = open(stream, 'rb').read()
ANY_NAME_RE = re.compile(rb'[A-Za-z]{2,5}_[A-Za-z0-9_]{2,45}\x00')
mismatched_keys = {}
missing_keys = {}
matched_keys = {}

pos = 0
while True:
    idx = sd.find(b'\x04\x00\x31\x33', pos)
    if idx == -1: break
    sz = struct.unpack_from('<I', sd, idx+4)[0]
    if 80 <= sz <= 600000 and idx+8+sz <= len(sd):
        chunk = sd[idx+8:idx+8+sz]
        for m in ANY_NAME_RE.finditer(chunk):
            name = m.group()[:-1].decode('ascii')
            nl = name.lower()
            if not (nl.startswith(('trn_', 'trs_', 'trt_')) or any(k in nl for k in ('sidewalk', 'curb', 'median', 'pavement', 'road'))):
                continue
            if nl.startswith(('sgn_', 'arc_window', 'arc_brick')): continue
            # Name is at offset +89 (0x59) from start of TextureInfo, BinKey is at +12 (0x0C) -> name_off - 77!
            no = m.start()
            stored_key = struct.unpack_from('<I', chunk, no - 77)[0] if no >= 77 else 0
            calc_key = bhash(name)
            in_d = stored_key in dodi_keys
            if stored_key != calc_key:
                mismatched_keys[name] = (stored_key, calc_key, in_d)
            if in_d:
                matched_keys[name] = stored_key
            else:
                missing_keys[name] = (stored_key, calc_key)
    pos = idx + 4

print(f'Matched BinKeys in STREAML5RA (TRN/TRS/TRT/sidewalk/curb): {len(matched_keys)}')
print(f'Missing BinKeys in STREAML5RA: {len(missing_keys)}')
print(f'Stored BinKey != BinHash(name): {len(mismatched_keys)}')
for k, v in sorted(mismatched_keys.items())[:20]:
    print(f'  KEY MISMATCH: {k:38s} stored=0x{v[0]:08X} calc=0x{v[1]:08X} in_dodi={v[2]}')

# Check missing road/sidewalk/curb/median/pavement keys specifically!
print('\n=== MISSING ROAD/SIDEWALK/CURB/MEDIAN/PAVEMENT BINKEYS IN STREAML5RA ===')
for k, v in sorted(missing_keys.items()):
    if any(w in k.lower() for w in ('pav', 'conc', 'road', 'sidewalk', 'curb', 'median', 'asph', 'cobble', 'brick', 'tile')):
        print(f'  MISS KEY: {k:38s} stored=0x{v[0]:08X} calc=0x{v[1]:08X}')

# 3. Check ALPHA channel of original tpf_v1_extracted files vs road_audit_dds!
print('\n=== ORIGINAL TPF_V1_EXTRACTED ALPHA CHECK FOR BIG ROAD/SIDEWALK FILES ===')
tpf_orig = r'<SCRATCH_DIR>\tpf_v1_extracted'
alpha_cnt = 0
for fp in sorted(glob.glob(os.path.join(tpf_orig, '*.*'))):
    if fp.endswith('.txt'): continue
    try:
        im = Image.open(fp)
        if im.mode in ('RGBA', 'LA'):
            amin, amax = im.getchannel('A').getextrema()
            if amin < 250 and im.size[0] >= 256 and im.size[1] >= 512:
                alpha_cnt += 1
                if alpha_cnt <= 15:
                    print(f'  HAS ALPHA: {os.path.basename(fp):18s} {im.size[0]:4d}x{im.size[1]:<4d} alpha=({amin}..{amax})')
    except Exception:
        pass
print(f'Total >=256x512 TPF v1 textures with alpha < 250: {alpha_cnt}')
