import struct, re

def jdlz_decompress(src):
    out_len, in_len = struct.unpack_from('<II', src, 8)
    out = bytearray(out_len)
    f1, f2 = 1, 1
    in_pos, out_pos = 16, 0
    while in_pos < len(src) and out_pos < out_len:
        if f1 == 1:
            f1 = src[in_pos] | 0x100; in_pos += 1
        if f2 == 1:
            f2 = src[in_pos] | 0x100; in_pos += 1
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

t = open(r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\CARS\R8\TEXTURES.BIN', 'rb').read()
print('=== TEXTURES.BIN (8 textures) ===')
for i in range(8):
    h, off, csz, dsz, _, _ = struct.unpack_from('<6I', t, 0x114 + 8 + i*24)
    magic, dsz2, csz2 = struct.unpack_from('<3I', t, off)
    raw = jdlz_decompress(t[off+24:off+csz2])
    names = [m.decode('ascii') for m in re.findall(rb'[A-Za-z0-9_]{4,48}', raw[-256:]) if bin_hash(m.decode('ascii')) == h]
    print(f'  Tex[{i}] hash=0x{h:08X} dsz={len(raw):6d} name={names}')

g = open(r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\CARS\R8\GEOMETRY.BIN', 'rb').read()
print('\n=== GEOMETRY.BIN (62 solids) ===')
for i in range(62):
    h, off, csz, dsz, _, _ = struct.unpack_from('<6I', g, 0x2A8 + 8 + i*24)
    magic, dsz2, csz2 = struct.unpack_from('<3I', g, off)
    raw = jdlz_decompress(g[off+24:off+csz2])
    # Search in raw for SolidObject name
    names = [m.decode('ascii') for m in re.findall(rb'[A-Za-z0-9_]{3,64}', raw[:512]) if bin_hash(m.decode('ascii')) == h]
    if not names:
        all_s = [m.decode('ascii') for m in re.findall(rb'[A-Za-z0-9_]{5,48}', raw[:512])]
        print(f'  Sol[{i:02d}] hash=0x{h:08X} dsz={len(raw):6d} ascii={all_s[:4]}')
    elif i < 20:
        print(f'  Sol[{i:02d}] hash=0x{h:08X} dsz={len(raw):6d} name={names[0]}')
