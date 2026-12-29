import os, struct, re

root = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi'
cars_dir = os.path.join(root, 'CARS')

def bhash(s):
    h = 0xFFFFFFFF
    for c in s.encode('ascii'):
        h = (h * 33 + c) & 0xFFFFFFFF
    return h

def jdlz_decompress(src):
    if src[:4] != b'JDLZ':
        return None
    raw_len, comp_len = struct.unpack_from('<II', src, 8)
    out = bytearray(raw_len)
    f1, f2 = 1, 1
    in_pos = 16
    out_pos = 0
    while in_pos < len(src) and out_pos < raw_len:
        if f1 == 1:
            f1 = src[in_pos] | 0x100
            in_pos += 1
        if f2 == 1:
            f2 = src[in_pos] | 0x100
            in_pos += 1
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
                    out[out_pos] = out[out_pos - t]
                    out_pos += 1
            f2 >>= 1
        else:
            out[out_pos] = src[in_pos]
            in_pos += 1
            out_pos += 1
        f1 >>= 1
    return bytes(out)

def get_streamed_blocks(data, table_chunk_id, container_id):
    blocks = []
    p = 8
    while p + 8 <= len(data):
        id1, sz1 = struct.unpack_from('<II', data, p)
        if id1 == container_id:
            p2 = p + 8
            e2 = p2 + sz1
            while p2 + 8 <= e2:
                id2, sz2 = struct.unpack_from('<II', data, p2)
                if id2 == table_chunk_id:
                    n = sz2 // 24
                    for i in range(n):
                        h, off, csz, rsz, u1, u2 = struct.unpack_from('<6I', data, p2+8+i*24)
                        blocks.append((h, off, csz, rsz))
                p2 += 8 + sz2
            break
        if p + 8 + sz1 > len(data): break
        p += 8 + sz1
    return blocks

def decompress_streamed_block(data, off, csz, rsz):
    # A streamed block can have 1 or more consecutive 0x55441122 sub-blocks (32KB chunks in Carbon!)
    end = off + csz
    pos = off
    chunks = []
    while pos + 24 <= end:
        magic, out_sz, in_sz, out_off, u1, u2 = struct.unpack_from('<6I', data, pos)
        if magic != 0x55441122:
            return None, f'bad_magic_0x{magic:08X}_at_{pos-off}'
        payload = data[pos+24 : pos+in_sz]
        if payload[:4] == b'JDLZ':
            dec = jdlz_decompress(payload)
            if dec is None: return None, 'jdlz_fail'
            chunks.append(dec)
        elif payload[:4] == b'HUFF':
            return None, 'HUFF'
        elif payload[:4] == b'RAWW':
            chunks.append(payload[16:16+out_sz])
        else:
            return None, f'unknown_comp_{payload[:4]}'
        pos += in_sz
        # Check next 0x55441122 (may be aligned to 4/16? Usually contiguous in_sz includes header 24)
    return b''.join(chunks), 'OK'

def parse_tpk_names(tp_path):
    d = open(tp_path, 'rb').read()
    blocks = get_streamed_blocks(d, 0x33310003, 0xB3310000)
    hashes = set()
    names = {}
    errors = []
    for h, off, csz, rsz in blocks:
        hashes.add(h)
        dec, st = decompress_streamed_block(d, off, csz, rsz)
        if st == 'OK' and dec:
            # Find TextureInfo chunk 0x33310004 inside decompressed block
            p = 0
            found = False
            while p + 8 <= len(dec):
                cid, sz = struct.unpack_from('<II', dec, p)
                if cid == 0x33310004 and sz >= 124:
                    # Name is null-term string at +0x59 (Carbon 148B TextureInfo) or +0x54
                    raw_n = dec[p+8+0x54 : p+8+sz]
                    m = re.search(rb'[A-Za-z0-9_\-\.]{3,40}', raw_n)
                    w, ht = struct.unpack_from('<HH', dec, p+8+0x38)
                    names[h] = (m.group().decode('ascii') if m else f'0x{h:08X}', w, ht)
                    found = True
                    break
                if cid in (0xB3300000, 0xB3310000):
                    p += 8
                else:
                    if sz > len(dec): break
                    p += 8 + sz
            if not found:
                # Try scanning dec for printable car texture name
                m = re.search(rb'[A-Z0-9]{2,}_[A-Z0-9_]{2,}', dec[:256])
                names[h] = (m.group().decode('ascii') if m else f'0x{h:08X}', -1, -1)
        elif st != 'HUFF':
            errors.append((hex(h), st, off, csz, rsz))
    return hashes, names, errors

def parse_geo_solids(gp_path):
    d = open(gp_path, 'rb').read()
    blocks = get_streamed_blocks(d, 0x00134004, 0x80134001)
    solids = []
    tex_refs = {}
    errors = []
    huff_cnt = 0
    for h, off, csz, rsz in blocks:
        dec, st = decompress_streamed_block(d, off, csz, rsz)
        if st == 'HUFF':
            huff_cnt += 1
            continue
        if st != 'OK' or not dec:
            errors.append((hex(h), st, off, csz, rsz))
            continue
        # Parse 0x80134010 SolidObject
        mname = f'0x{h:08X}'
        tlist = []
        def scan_s(s, e):
            nonlocal mname
            pos = s
            while pos + 8 <= e:
                cid, sz = struct.unpack_from('<II', dec, pos)
                if pos + 8 + sz > e: break
                bs, be = pos + 8, pos + 8 + sz
                if cid == 0x80134010:
                    scan_s(bs, be)
                elif cid == 0x00134011:
                    o = bs
                    while o + 4 <= be and struct.unpack_from('<I', dec, o)[0] == 0x11111111: o += 4
                    if o + 0xA0 < be:
                        mname = dec[o+0xA0:be].split(b'\x00', 1)[0].decode('ascii', errors='replace')
                elif cid == 0x00134012:
                    o = bs
                    while o + 4 <= be and struct.unpack_from('<I', dec, o)[0] == 0x11111111: o += 4
                    for k in range(o, be - 7, 8):
                        th = struct.unpack_from('<I', dec, k)[0]
                        if th != 0 and th != 0x11111111:
                            tlist.append(th)
                pos = be
        scan_s(0, len(dec))
        solids.append(mname)
        for th in tlist:
            tex_refs.setdefault(th, []).append(mname)
    return solids, tex_refs, errors, huff_cnt

# Collect shared textures from CARS\TEXTURES.BIN + WHEELS + TIRES + BRAKES
shared_tex = set()
for rel in ['TEXTURES.BIN', r'BRAKES\TEXTURES.BIN', r'TIRES\TEXTURES.BIN',
            r'WHEELS\TEXTURES.BIN', r'WHEELS2\TEXTURES.BIN', r'WHEELS3\TEXTURES.BIN',
            r'WHEELS4\TEXTURES.BIN', r'WHEELS5\TEXTURES.BIN', r'WHEELS6\TEXTURES.BIN']:
    p = os.path.join(cars_dir, rel)
    if os.path.isfile(p):
        d = open(p, 'rb').read()
        # grab all 0x33310002 hashes
        p1 = 0
        idx = d.find(b'\x02\x00\x31\x33')
        while idx != -1:
            sz = struct.unpack_from('<I', d, idx+4)[0]
            if sz < 200000 and idx+8+sz <= len(d):
                for o in range(idx+8, idx+8+sz-7, 8):
                    shared_tex.add(struct.unpack_from('<I', d, o)[0])
            idx = d.find(b'\x02\x00\x31\x33', idx+4)

print(f'Shared CARS texture hashes: {len(shared_tex)}')

# Load hash dict from Binary mainkeys + userkeys to resolve texture names!
hash_names = {}
for hf in [r'<BINARY_DIR>\mainkeys\carbon.txt',
           r'<BINARY_DIR>\userkeys\carbon.txt']:
    if os.path.isfile(hf):
        for line in open(hf, 'r', errors='ignore'):
            w = line.strip()
            if w: hash_names[bhash(w)] = w

target_cars = ['AGERA', 'CCX', 'HP2010CCXR', 'REGERA', 'R8', 'R8LMS', 'R8PROD',
               'CMWDIABLO', 'GALLARDO', 'MURCIELAGO', 'MURCIELAGO640', 'RR3COUNTACH', 'S2UREVENTON', 'TERZO']

for cname in target_cars:
    cp = os.path.join(cars_dir, cname)
    th, tnames, terr = parse_tpk_names(os.path.join(cp, 'TEXTURES.BIN'))
    solids, trefs, gerr, huff = parse_geo_solids(os.path.join(cp, 'GEOMETRY.BIN'))

    # Build standard runtime hashes
    rt = set()
    for suf in ['SKIN1', 'SKIN1_SKIN', 'SKIN2', 'SKIN3', 'SKIN4', 'DECAL', 'VINYL', 'LICENSEPLATE',
                'WINDOW_FRONT', 'WINDOW_REAR', 'WINDOW_LEFT_FRONT', 'WINDOW_RIGHT_FRONT',
                'WINDOW_LEFT_REAR', 'WINDOW_RIGHT_REAR', 'DAMAGE_GLASS', 'METAL_SWATCH',
                'CARBONFIBRE', 'CARBONFIBRE_MASK', 'TIRE', 'TIRE_N', 'BRAKEDISC', 'CALIPER',
                'DEFAULT_INTERIOR', 'DUMMY_SKIN1', 'DUMMY_VINYL', 'DUMMY_WHEEL', 'DUMMY_SPINNER',
                'DUMMY_DECAL1', 'DUMMY_DECAL2', 'DUMMY_DECAL3', 'DUMMY_DECAL4', 'DUMMY_DECAL5',
                'KIT00_DECAL', 'KIT01_DECAL', 'KIT02_DECAL', 'KIT03_DECAL', 'KIT04_DECAL', 'KIT05_DECAL',
                'KITW01_DECAL', 'KITW02_DECAL', 'KITW03_DECAL', 'KITW04_DECAL', 'KITW05_DECAL',
                'KIT00_HEADLIGHT', 'KIT00_BRAKELIGHT', 'KIT00_INTERIOR', 'MISC', 'BADGING', 'BADGING_N',
                'INTERIOR', 'TIRE_STYLE01', 'TIRE_STYLE01_N', 'DEFAULT_VINYL', 'VINYL_DUMMY',
                'CARBONFIBER', 'CARBONFIBER_N', 'CAR_HEADLIGHT', 'CAR_BRAKELIGHT']:
        rt.add(bhash(suf))
        rt.add(bhash(f'{cname}_{suf}'))
        hash_names.setdefault(bhash(f'{cname}_{suf}'), f'{cname}_{suf}')
    for k in range(20):
        for pfx in [f'KIT{k:02d}', f'KITW{k:02d}']:
            for suf in ['DECAL', 'SKIN1', 'VINYL', 'HEADLIGHT', 'BRAKELIGHT']:
                rt.add(bhash(f'{cname}_{pfx}_{suf}'))

    missing = {h: ms for h, ms in trefs.items() if h not in th and h not in shared_tex and h not in rt}
    print(f'\n=== {cname} === solids={len(solids)} (huff={huff}, geo_err={len(gerr)}) | tex={len(th)} (tex_err={len(terr)}) | MISSING_TEX={len(missing)}')
    if terr: print('  TEX ERRORS:', terr[:5])
    if gerr: print('  GEO ERRORS:', gerr[:5])
    print('  LOCAL TEX:', ', '.join(f'{v[0]}({v[1]}x{v[2]})' for v in sorted(tnames.values())))
    for mh, ms in sorted(missing.items()):
        rn = hash_names.get(mh, f'0x{mh:08X}')
        print(f'  *** MISSING TEX: {rn} (0x{mh:08X}) used by {len(ms)} meshes: {ms[:4]}')
