import struct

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

# Check AGERA GEOMETRY.BIN & TEXTURES.BIN top chunks
for fn in ['GEOMETRY.BIN', 'TEXTURES.BIN']:
    d = open(r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\CARS\AGERA\\' + fn, 'rb').read()
    print(f'=== AGERA {fn} ({len(d)} B) ===')
    pos = 0
    for _ in range(5):
        if pos + 8 > len(d): break
        cid, csz = struct.unpack_from('<II', d, pos)
        print(f'  0x{pos:X}: id=0x{cid:08X} sz=0x{csz:X}')
        if cid & 0x80000000:
            p2 = pos + 8
            for _ in range(6):
                if p2 + 8 > pos + 8 + csz: break
                c2, s2 = struct.unpack_from('<II', d, p2)
                print(f'    0x{p2:X}: id=0x{c2:08X} sz=0x{s2:X}')
                p2 += 8 + s2
        pos += 8 + csz

# Check decompressed Sol[01] chunks & Tex[0] tail
g = open(r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\CARS\R8\GEOMETRY.BIN', 'rb').read()
for idx in [0, 1, 9]:
    h, off, csz, dsz, _, _ = struct.unpack_from('<6I', g, 0x2A8 + 8 + idx*24)
    magic, dsz2, csz2 = struct.unpack_from('<3I', g, off)
    raw = jdlz_decompress(g[off+24:off+csz2])
    print(f'\n=== Regera Sol[{idx}] (len={len(raw)}, hash=0x{h:08X}) ===')
    pos = 0
    while pos + 8 <= len(raw):
        cid, sz = struct.unpack_from('<II', raw, pos)
        print(f'  0x{pos:04X}: id=0x{cid:08X} sz=0x{sz:X}')
        if cid == 0x80134010:
            p2 = pos + 8
            end2 = pos + 8 + sz
            while p2 + 8 <= end2:
                c2, s2 = struct.unpack_from('<II', raw, p2)
                print(f'    0x{p2:04X}: id=0x{c2:08X} sz=0x{s2:X}')
                if c2 == 0x00134011:
                    # print hash at +0x10 and string at +0xA0
                    sub = raw[p2+8:p2+8+s2]
                    print(f'      0x134011 len={len(sub)} h_at_0x10=0x{struct.unpack_from("<I",sub,0x10)[0]:08X} tail={sub[0x98:]}')
                if c2 == 0x00134012:
                    sub = raw[p2+8:p2+8+s2]
                    hashes = [hex(struct.unpack_from('<I', sub, k)[0]) for k in range(0, len(sub), 8)]
                    print(f'      0x134012 tex_hashes ({len(hashes)}): {hashes}')
                p2 += 8 + s2
        pos += 8 + sz

t = open(r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\CARS\R8\TEXTURES.BIN', 'rb').read()
h, off, csz, dsz, _, _ = struct.unpack_from('<6I', t, 0x114 + 8)
magic, dsz2, csz2 = struct.unpack_from('<3I', t, off)
raw = jdlz_decompress(t[off+24:off+csz2])
print(f'\n=== Regera Tex[0] (len={len(raw)}, hash=0x{h:08X}) ===')
print('  last 224 bytes:', raw[-224:].hex())
print('  last 128 ascii:', repr(raw[-128:]))
