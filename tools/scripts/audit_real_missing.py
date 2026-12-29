import os, struct, re

dodi = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi'
cars_dir = os.path.join(dodi, 'CARS')

def bhash(s):
    h = 0xFFFFFFFF
    for c in s.encode('ascii'):
        h = (h * 33 + c) & 0xFFFFFFFF
    return h

def jdlz_decompress(src):
    if src[:4] != b'JDLZ': return None
    raw_len, comp_len = struct.unpack_from('<II', src, 8)
    out = bytearray(raw_len)
    f1, f2 = 1, 1
    in_pos, out_pos = 16, 0
    while in_pos < len(src) and out_pos < raw_len:
        if f1 == 1:
            f1 = src[in_pos] | 0x100; in_pos += 1
        if f2 == 1:
            f2 = src[in_pos] | 0x100; in_pos += 1
        if f1 & 1:
            if f2 & 1:
                length = (src[in_pos+1] | ((src[in_pos] & 0xF0) << 4)) + 3
                t = (src[in_pos] & 0x0F) + 1
            else:
                t = (src[in_pos+1] | ((src[in_pos] & 0xE0) << 3)) + 17
                length = (src[in_pos] & 0x1F) + 3
            in_pos += 2
            for _ in range(length):
                if out_pos < raw_len:
                    out[out_pos] = out[out_pos - t]; out_pos += 1
            f2 >>= 1
        else:
            out[out_pos] = src[in_pos]; in_pos += 1; out_pos += 1
        f1 >>= 1
    return bytes(out)

# 1. Load all global+CARS texture hashes
global_tex = set()
hash_names = {}
for line in open(r'<SCRATCH_DIR>\global_tex_hashes.txt'):
    parts = line.strip().split()
    if parts:
        h = int(parts[0], 16)
        global_tex.add(h)
        if len(parts) > 1: hash_names[h] = parts[1]

for rel in ['TEXTURES.BIN', r'BRAKES\TEXTURES.BIN', r'TIRES\TEXTURES.BIN',
            r'WHEELS\TEXTURES.BIN', r'WHEELS2\TEXTURES.BIN', r'WHEELS3\TEXTURES.BIN',
            r'WHEELS4\TEXTURES.BIN', r'WHEELS5\TEXTURES.BIN', r'WHEELS6\TEXTURES.BIN']:
    p = os.path.join(cars_dir, rel)
    if os.path.isfile(p):
        d = open(p, 'rb').read()
        idx = d.find(b'\x02\x00\x31\x33')
        while idx != -1:
            sz = struct.unpack_from('<I', d, idx+4)[0]
            if sz < 200000 and idx+8+sz <= len(d):
                for o in range(idx+8, idx+8+sz-7, 8):
                    global_tex.add(struct.unpack_from('<I', d, o)[0])
            idx = d.find(b'\x02\x00\x31\x33', idx+4)

for hf in [r'<BINARY_DIR>\mainkeys\carbon.txt',
           r'<BINARY_DIR>\userkeys\carbon.txt']:
    if os.path.isfile(hf):
        for line in open(hf, 'r', errors='ignore'):
            w = line.strip()
            if w: hash_names.setdefault(bhash(w), w)

# Add known runtime / CARS\TEXTURES.BIN names from vanilla Carbon (headlights/brakelights/damage/driver/rotor/doorline/etc.)
vanilla_shared = {
    0x000BCBBF, 0x01F40B32, 0x02B52399, 0x1B049702, 0x236BD9CE, 0x267D188C,
    0x30E7076E, 0x32283A11, 0x3617DCFC, 0x36C0E5D4, 0x427B4565, 0x4E8CF857,
    0x68100815, 0x69C032B9, 0x69C032BA, 0x69C032BD, 0x7811C147, 0x7811C148,
    0x7811C14A, 0x7811C14B, 0x8C283C65, 0xA532FC46, 0xA7E6EA53, 0xADC991DB,
    0xBD1F0E0A, 0xC6EDE248, 0xCC772AFB, 0xD947F346, 0xDA97D5C7, 0xDA97E6CB,
    0xE38806E3, 0xF68EF19F
}
global_tex |= vanilla_shared

def get_streamed_blocks(data, table_chunk_id, container_id):
    blocks = []
    p = 8
    while p + 8 <= len(data):
        id1, sz1 = struct.unpack_from('<II', data, p)
        if id1 == container_id:
            p2, e2 = p + 8, p + 8 + sz1
            while p2 + 8 <= e2:
                id2, sz2 = struct.unpack_from('<II', data, p2)
                if id2 == table_chunk_id:
                    for i in range(sz2 // 24):
                        h, off, csz, rsz, u1, u2 = struct.unpack_from('<6I', data, p2+8+i*24)
                        blocks.append((h, off, csz, rsz))
                p2 += 8 + sz2
            break
        if p + 8 + sz1 > len(data): break
        p += 8 + sz1
    return blocks

def dec_block(data, off, csz):
    end = off + csz
    pos = off
    chunks = []
    while pos + 24 <= end:
        magic, osz, isz, ooff, _, _ = struct.unpack_from('<6I', data, pos)
        if magic != 0x55441122: return None
        pay = data[pos+24:pos+isz]
        if pay[:4] == b'JDLZ':
            dec = jdlz_decompress(pay)
            if not dec: return None
            chunks.append(dec)
        elif pay[:4] == b'RAWW':
            chunks.append(pay[16:16+osz])
        else:
            return None
        pos += isz
    return b''.join(chunks)

# Parse DBModelParts dump
dmp_parts = {}
cur = None
for line in open(r'<SCRATCH_DIR>\dmp_dump.txt'):
    if line.startswith('=== '):
        cur = line.split()[1]
        dmp_parts[cur] = []
    elif line.startswith('  PART ') and cur:
        pn = line.split()[1]
        dmp_parts[cur].append((pn, line.strip()))

cars = ['TERZO', 'GALLARDO', 'MURCIELAGO', 'MURCIELAGO640', 'CMWDIABLO', 'RR3COUNTACH', 'S2UREVENTON',
        'REGERA', 'AGERA', 'CCX', 'HP2010CCXR', 'R8', 'R8LMS', 'R8PROD']

for cname in cars:
    cp = os.path.join(cars_dir, cname)
    td = open(os.path.join(cp, 'TEXTURES.BIN'), 'rb').read()
    gd = open(os.path.join(cp, 'GEOMETRY.BIN'), 'rb').read()
    local_tex = {b[0] for b in get_streamed_blocks(td, 0x33310003, 0xB3310000)}

    # Runtime hashes for this car
    rt = set()
    for suf in ['SKIN1', 'SKIN1_SKIN', 'SKIN2', 'SKIN3', 'SKIN4', 'DECAL', 'VINYL', 'LICENSEPLATE',
                'WINDOW_FRONT', 'WINDOW_REAR', 'WINDOW_LEFT_FRONT', 'WINDOW_RIGHT_FRONT',
                'WINDOW_LEFT_REAR', 'WINDOW_RIGHT_REAR', 'DAMAGE_GLASS', 'METAL_SWATCH',
                'CARBONFIBRE', 'CARBONFIBRE_MASK', 'TIRE', 'TIRE_N', 'BRAKEDISC', 'CALIPER',
                'DEFAULT_INTERIOR', 'DUMMY_SKIN1', 'DUMMY_VINYL', 'DUMMY_WHEEL', 'DUMMY_SPINNER',
                'DUMMY_DECAL1', 'DUMMY_DECAL2', 'DUMMY_DECAL3', 'DUMMY_DECAL4', 'DUMMY_DECAL5']:
        rt.add(bhash(suf)); rt.add(bhash(f'{cname}_{suf}'))
    for k in range(20):
        for pfx in [f'KIT{k:02d}', f'KITW{k:02d}']:
            for suf in ['DECAL', 'SKIN1', 'VINYL', 'HEADLIGHT', 'BRAKELIGHT']:
                rt.add(bhash(f'{cname}_{pfx}_{suf}'))

    solids = set()
    missing_tex = {}
    for h, off, csz, rsz in get_streamed_blocks(gd, 0x00134004, 0x80134001):
        dec = dec_block(gd, off, csz)
        if not dec: continue
        mname = [f'0x{h:08X}']
        tlist = []
        def scan_s(s, e):
            pos = s
            while pos + 8 <= e:
                cid, sz = struct.unpack_from('<II', dec, pos)
                if pos + 8 + sz > e: break
                bs, be = pos + 8, pos + 8 + sz
                if cid == 0x80134010: scan_s(bs, be)
                elif cid == 0x00134011:
                    o = bs
                    while o + 4 <= be and struct.unpack_from('<I', dec, o)[0] == 0x11111111: o += 4
                    if o + 0xA0 < be:
                        mname[0] = dec[o+0xA0:be].split(b'\x00', 1)[0].decode('ascii', errors='replace')
                elif cid == 0x00134012:
                    o = bs
                    while o + 4 <= be and struct.unpack_from('<I', dec, o)[0] == 0x11111111: o += 4
                    for k in range(o, be - 7, 8):
                        th = struct.unpack_from('<I', dec, k)[0]
                        if th != 0 and th != 0x11111111: tlist.append(th)
                pos = be
        scan_s(0, len(dec))
        solids.add(mname[0])
        for th in tlist:
            if th not in local_tex and th not in global_tex and th not in rt:
                missing_tex.setdefault(th, []).append(mname[0])

    # Check DBModelParts pointing to kits/parts that don't exist in GEOMETRY.BIN!
    base_solids = {re.sub(r'_[A-E]$', '', s) for s in solids}
    dmp_missing = []
    for pn, full in dmp_parts.get(cname, []):
        if pn.endswith('_BASE') or 'WINDOW' in pn or 'KIT' in pn or 'BODY' in pn or 'HOOD' in pn or 'BUMPER' in pn or 'SKIRT' in pn or 'SPOILER' in pn:
            if pn.startswith(cname + '_') and pn not in base_solids and (pn + '_T0') not in base_solids and 'DAMAGE' not in pn and 'DECAL' not in pn and 'ATTACHMENT' not in pn:
                dmp_missing.append(pn)

    print(f'{cname:14s}: solids={len(solids):4d} | REAL_MISSING_TEX={len(missing_tex)} | DMP_NO_MESH={len(dmp_missing)}')
    for mh, ms in sorted(missing_tex.items()):
        print(f'   !!! MISSING TEX: {hash_names.get(mh, hex(mh))} (0x{mh:08X}) -> {len(ms)} meshes: {ms[:4]}')
    if dmp_missing and len(dmp_missing) <= 25:
        print(f'   DMP without mesh: {dmp_missing[:12]}')
    elif len(dmp_missing) > 25:
        print(f'   DMP without mesh ({len(dmp_missing)}): {dmp_missing[:10]} ...')
