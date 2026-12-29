import struct, re

def jdlz_decompress(src):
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

def bin_hash(s):
    h = 0xFFFFFFFF
    for c in s.encode('ascii'):
        h = (h * 33 + c) & 0xFFFFFFFF
    return h

# Collect the 8 texture hashes
t = open(r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\CARS\R8\TEXTURES.BIN', 'rb').read()
tex_map = {}
for i in range(8):
    h, off, csz, dsz, _, _ = struct.unpack_from('<6I', t, 0x114 + 8 + i*24)
    magic, dsz2, csz2 = struct.unpack_from('<3I', t, off)
    raw = jdlz_decompress(t[off+24:off+csz2])
    # Verify exact offsets of TextureInfo in raw!
    # Check where h appears in raw[-256:]
    h_bytes = struct.pack('<I', h)
    pos_h = raw.rfind(h_bytes)
    names = [m.decode('ascii') for m in re.findall(rb'[A-Za-z0-9_]{4,48}', raw[-256:]) if bin_hash(m.decode('ascii')) == h]
    nm = names[0]
    pos_nm = raw.rfind(nm.encode('ascii'))
    print(f'Tex[{i}]: {nm:30s} len={len(raw):6d} hash_from_end={len(raw)-pos_h} name_from_end={len(raw)-pos_nm} len_byte={raw[pos_nm-1]}')
    tex_map[h] = (nm, nm.replace('R8_', 'REGERA_', 1))

# Scan all 62 solids for occurrences of any tex_map hash inside chunks!
g = open(r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\CARS\R8\GEOMETRY.BIN', 'rb').read()
chunk_hits = {}
for i in range(62):
    h, off, csz, dsz, _, _ = struct.unpack_from('<6I', g, 0x2A8 + 8 + i*24)
    magic, dsz2, csz2 = struct.unpack_from('<3I', g, off)
    raw = jdlz_decompress(g[off+24:off+csz2])
    # Walk subchunks of 0x80134010
    p = 8
    while p + 8 <= len(raw):
        cid, sz = struct.unpack_from('<II', raw, p)
        sub = raw[p+8:p+8+sz]
        for th, (old_nm, new_nm) in tex_map.items():
            tb = struct.pack('<I', th)
            cnt = sub.count(tb)
            if cnt:
                chunk_hits[hex(cid)] = chunk_hits.get(hex(cid), 0) + cnt
        p += 8 + sz
print('\nTexture hash occurrences inside GEOMETRY.BIN subchunks:', chunk_hits)
