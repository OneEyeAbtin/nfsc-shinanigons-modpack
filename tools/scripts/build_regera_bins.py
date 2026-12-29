import os, struct, shutil

def bin_hash(s):
    h = 0xFFFFFFFF
    for c in s.encode('ascii'):
        h = (h * 33 + c) & 0xFFFFFFFF
    return h

def jdlz_decompress_exact_nfsc(src):
    # Exact replica of NFSC.exe 0x0069C5CB JDLZDecompress!
    assert src[:4] == b'JDLZ' and src[4] == 2
    out_len, in_len = struct.unpack_from('<II', src, 8)
    assert in_len == len(src), f'in_len {in_len} != len {len(src)}'
    out = bytearray(out_len)
    edx = 16
    f1 = src[edx] | 0x100; edx += 1
    f2 = src[edx] | 0x100; edx += 1
    ebx = in_len - 18
    out_pos = 0
    steps = 0
    while ebx != 0:
        steps += 1
        assert steps <= out_len * 3 + 1000, f'INFINITE LOOP! ebx=0x{ebx:08X}'
        if f1 & 1:
            if f2 & 1:
                length = (src[edx+1] | ((src[edx] & 0xF0) << 4)) + 3
                dist = (src[edx] & 0x0F) + 1
            else:
                dist = (src[edx+1] | ((src[edx] & 0xE0) << 3)) + 17
                length = (src[edx] & 0x1F) + 3
            for _ in range(length):
                if out_pos < out_len:
                    out[out_pos] = out[out_pos - dist]
                    out_pos += 1
            f2 >>= 1
            edx += 2
            ebx = (ebx - 2) & 0xFFFFFFFF
        else:
            if out_pos < out_len:
                out[out_pos] = src[edx]
                out_pos += 1
                edx += 1
            ebx = (ebx - 1) & 0xFFFFFFFF
        f1 >>= 1
        if f1 == 1:
            assert edx < len(src), f'f1 REFILL OVERRUN! ebx=0x{ebx:08X} out={out_pos}/{out_len}'
            f1 = src[edx] | 0x100; edx += 1
            ebx = (ebx - 1) & 0xFFFFFFFF
        if f2 == 1:
            assert edx < len(src), f'f2 REFILL OVERRUN! ebx=0x{ebx:08X} out={out_pos}/{out_len}'
            f2 = src[edx] | 0x100; edx += 1
            ebx = (ebx - 1) & 0xFFFFFFFF
    assert out_pos == out_len, f'out_pos {out_pos} != {out_len}'
    assert edx == in_len, f'edx {edx} != in_len {in_len}'
    return bytes(out)

def jdlz_decompress_orig(src):
    # Original files may have 1 extra unused pad byte after stream end, so check out_pos == out_len
    out_len, in_len = struct.unpack_from('<II', src, 8)
    out = bytearray(out_len)
    f1, f2 = 1, 1
    in_pos, out_pos = 16, 0
    while in_pos < len(src) and out_pos < out_len:
        if f1 == 1: f1 = src[in_pos] | 0x100; in_pos += 1
        if f2 == 1: f2 = src[in_pos] | 0x100; in_pos += 1
        if f1 & 1:
            if f2 & 1:
                length = (src[in_pos+1] | ((src[in_pos] & 0xF0) << 4)) + 3
                dist = (src[in_pos] & 0x0F) + 1
            else:
                dist = (src[in_pos+1] | ((src[in_pos] & 0xE0) << 3)) + 17
                length = (src[in_pos] & 0x1F) + 3
            in_pos += 2
            for _ in range(length):
                if out_pos >= out_len: break
                out[out_pos] = out[out_pos - dist]
                out_pos += 1
            f2 >>= 1
        else:
            out[out_pos] = src[in_pos]
            out_pos += 1; in_pos += 1
        f1 >>= 1
    return bytes(out)

def jdlz_compress_literal_safe(raw):
    body = bytearray()
    n = len(raw)
    i = 0
    first = True
    while i < n:
        body.append(0x00)
        if first:
            body.append(0x00)
            first = False
        end = min(i + 8, n)
        body.extend(raw[i:end])
        i = end
    # CRITICAL: If n % 8 == 0, NFSC.exe's JDLZDecompress refills f1 AFTER the last literal byte!
    # Appending 1 trailing 0x00 byte makes ebx drop 1 -> 0 cleanly instead of underflowing 0 -> 0xFFFFFFFF!
    if n > 0 and (n % 8) == 0:
        body.append(0x00)
    in_len = 16 + len(body)
    hdr = b'JDLZ' + bytes([0x02, 0x10, 0x00, 0x00]) + struct.pack('<II', n, in_len)
    res = hdr + bytes(body)
    dec = jdlz_decompress_exact_nfsc(res)
    assert dec == raw, 'Exact NFSC JDLZ roundtrip mismatch!'
    return res

def pack_compblock(raw):
    comp = jdlz_compress_literal_safe(raw)
    csz_incl = 24 + len(comp)
    blk = struct.pack('<6I', 0x55441122, len(raw), csz_incl, 0, 0, 0) + comp
    return blk, csz_incl

SRC = r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\CARS\R8'
OUT = r'<SCRATCH_DIR>\regera_addon\CARS\REGERA'
os.makedirs(OUT, exist_ok=True)

# 1. TEXTURES.BIN
t = open(os.path.join(SRC, 'TEXTURES.BIN'), 'rb').read()
tex_entries = []
tex_hash_map = {}
for i in range(8):
    old_h, off, csz, dsz, unk4, unk5 = struct.unpack_from('<6I', t, 0x114 + 8 + i*24)
    magic, dsz2, csz2 = struct.unpack_from('<3I', t, off)
    raw = bytearray(jdlz_decompress_orig(t[off+24:off+csz2]))
    old_nm = bytes(raw[len(raw) - 59 : len(raw) - 12]).split(b'\x00')[0].decode('ascii')
    new_nm = 'REGERA_' + old_nm[3:]
    new_h = bin_hash(new_nm)
    tex_hash_map[old_h] = new_h
    struct.pack_into('<I', raw, len(raw) - 136, new_h)
    nb = new_nm.encode('ascii')
    raw[len(raw) - 59 : len(raw) - 12] = nb + b'\x00' * (47 - len(nb))
    tex_entries.append((new_h, bytes(raw), unk4, unk5))
tex_entries.sort(key=lambda x: x[0])

tex_hdr = bytearray(t[:0x200])
tex_body = bytearray()
cur_off = 0x200
for i, (new_h, raw, unk4, unk5) in enumerate(tex_entries):
    blk, csz_incl = pack_compblock(raw)
    struct.pack_into('<II', tex_hdr, 0xCC + 8 + i*8, new_h, 0)
    struct.pack_into('<6I', tex_hdr, 0x114 + 8 + i*24, new_h, cur_off, csz_incl, len(raw), unk4, unk5)
    tex_body.extend(blk)
    cur_off += len(blk)
    pad = (16 - (cur_off % 16)) % 16
    if pad:
        tex_body.extend(b'\x00' * pad)
        cur_off += pad
tex_out = tex_hdr + tex_body
struct.pack_into('<I', tex_out, 4, len(tex_out) - 8)
open(os.path.join(OUT, 'TEXTURES.BIN'), 'wb').write(tex_out)
print(f'[VERIFIED 8/8] REGERA TEXTURES.BIN ({len(tex_out):,} B) passed exact NFSC.exe JDLZ simulation!')

# 2. GEOMETRY.BIN
g = open(os.path.join(SRC, 'GEOMETRY.BIN'), 'rb').read()
n_sol = 0x5D0 // 24
sol_entries = []
for i in range(n_sol):
    old_h, off, csz, dsz, unk4, unk5 = struct.unpack_from('<6I', g, 0x2A8 + 8 + i*24)
    magic, dsz2, csz2 = struct.unpack_from('<3I', g, off)
    raw = bytearray(jdlz_decompress_orig(g[off+24:off+csz2]))
    if old_h == 0:
        sol_entries.append((0, bytes(raw), unk4, unk5))
        continue
    p = 8
    new_h = old_h
    while p + 8 <= len(raw):
        cid, sz = struct.unpack_from('<II', raw, p)
        if cid == 0x00134011:
            old_nm = bytes(raw[p + 8 + 0xA0 : p + 8 + sz]).split(b'\x00')[0].decode('ascii')
            new_nm = 'REGERA_' + old_nm[3:]
            new_h = bin_hash(new_nm)
            struct.pack_into('<I', raw, p + 8 + 0x10, new_h)
            nb = new_nm.encode('ascii')
            raw[p + 8 + 0xA0 : p + 8 + sz] = nb + b'\x00' * ((sz - 0xA0) - len(nb))
        elif cid == 0x00134012:
            for k in range(0, sz, 8):
                th = struct.unpack_from('<I', raw, p + 8 + k)[0]
                if th in tex_hash_map:
                    struct.pack_into('<I', raw, p + 8 + k, tex_hash_map[th])
        p += 8 + sz
    sol_entries.append((new_h, bytes(raw), unk4, unk5))
sol_entries.sort(key=lambda x: x[0])

geo_hdr = bytearray(g[:0x900])
geo_body = bytearray()
cur_off = 0x900
for i, (new_h, raw, unk4, unk5) in enumerate(sol_entries):
    blk, csz_incl = pack_compblock(raw)
    struct.pack_into('<II', geo_hdr, 0xB0 + 8 + i*8, new_h, 0)
    struct.pack_into('<6I', geo_hdr, 0x2A8 + 8 + i*24, new_h, cur_off, csz_incl, len(raw), unk4, unk5)
    geo_body.extend(blk)
    cur_off += len(blk)
    pad = (16 - (cur_off % 16)) % 16
    if pad:
        geo_body.extend(b'\x00' * pad)
        cur_off += pad
geo_out = geo_hdr + geo_body
struct.pack_into('<I', geo_out, 4, len(geo_out) - 8)
open(os.path.join(OUT, 'GEOMETRY.BIN'), 'wb').write(geo_out)
print(f'[VERIFIED 62/62] REGERA GEOMETRY.BIN ({len(geo_out):,} B) passed exact NFSC.exe JDLZ simulation!')

# Deploy to both builds!
for b in ['Shinanigons - Cyberpunk', 'Shinanigons - Dodi']:
    dst = rf'<PROJECT_ROOT>\Shinanigons\{b}\CARS\REGERA'
    shutil.copy2(os.path.join(OUT, 'GEOMETRY.BIN'), os.path.join(dst, 'GEOMETRY.BIN'))
    shutil.copy2(os.path.join(OUT, 'TEXTURES.BIN'), os.path.join(dst, 'TEXTURES.BIN'))
    print(f'[DEPLOYED] Fixed REGERA BINs -> {b}\\CARS\\REGERA\\')
