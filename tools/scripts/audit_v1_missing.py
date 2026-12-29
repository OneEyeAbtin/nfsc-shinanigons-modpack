import os, struct, zlib

V1_DIR = r"<SCRATCH_DIR>\tpf_v1_extracted"
DODI_TPK = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN"
RAW_DIR = r"<PROJECT_ROOT>\raw\Need for Speed Carbon"

# Parse v1 texmod.def or log
v1_hashes = {}
for fn in os.listdir(V1_DIR):
    if fn.lower().endswith(('.def', '.txt')):
        for line in open(os.path.join(V1_DIR, fn), 'r', errors='ignore'):
            if '|' in line:
                h, f = line.strip().split('|', 1)
                v1_hashes[int(h, 16)] = f.strip()

print(f"TPF v1 hashes in def: {len(v1_hashes)}")

# Existing texture names in DodiRemastered\TEXTURES.BIN
import re
dd = open(DODI_TPK, 'rb').read()
in_dodi = set()
pos = 0
while True:
    t4 = dd.find(b'\x04\x00\x31\x33', pos)
    if t4 == -1: break
    sz = struct.unpack_from('<I', dd, t4+4)[0]
    if 92 <= sz <= 500000 and t4+8+sz <= len(dd):
        cur = t4 + 8
        end4 = t4 + 8 + sz
        while cur + 92 <= end4:
            nlen = dd[cur + 88]
            if nlen == 0 or cur + 89 + nlen > end4: break
            nm = dd[cur+89:cur+89+nlen].split(b'\x00', 1)[0].decode('ascii', errors='ignore')
            in_dodi.add(nm.upper())
            cur += 89 + nlen
    pos = t4 + 4
print(f"Existing names in DodiRemastered\\TEXTURES.BIN: {len(in_dodi)}")

# Scan STREAML5RA.BUN + STREAML5RB.BUN + GLOBALB.LZC + INGAMEA.BUN for all v1 hashes!
matched = {}
for rel in [r"TRACKS\STREAML5RA.BUN", r"TRACKS\STREAML5RB.BUN"]:
    buf = open(os.path.join(RAW_DIR, rel), 'rb').read()
    nn = len(buf)
    pos = 0
    while True:
        t4 = buf.find(b'\x04\x00\x31\x33', pos)
        if t4 == -1: break
        t4_sz = struct.unpack_from('<I', buf, t4 + 4)[0]
        if t4_sz < 92 or t4_sz > 500000 or t4 + 8 + t4_sz > nn:
            pos = t4 + 4
            continue
        t2 = buf.find(b'\x02\x00\x32\x33', t4 + 8 + t4_sz, min(nn, t4 + 8 + t4_sz + 100000))
        if t2 == -1:
            pos = t4 + 4
            continue
        t2_sz = struct.unpack_from('<I', buf, t2 + 4)[0]
        p_start = t2 + 8
        while p_start < t2 + 8 + min(t2_sz, 256) and buf[p_start:p_start+4] == b'\x11\x11\x11\x11':
            p_start += 4
        cur = t4 + 8
        end4 = t4 + 8 + t4_sz
        while cur + 92 <= end4:
            nlen = buf[cur + 88]
            if nlen == 0 or cur + 89 + nlen > end4: break
            name = buf[cur + 89 : cur + 89 + nlen].split(b'\x00', 1)[0].decode('ascii', errors='ignore')
            doff = struct.unpack_from('<I', buf, cur + 20)[0]
            m0   = struct.unpack_from('<I', buf, cur + 36)[0]
            w    = struct.unpack_from('<H', buf, cur + 40)[0]
            h    = struct.unpack_from('<H', buf, cur + 42)[0]
            if m0 > 0 and p_start + doff + m0 <= t2 + 8 + t2_sz:
                c = (~zlib.crc32(buf[p_start + doff : p_start + doff + m0])) & 0xFFFFFFFF
                if c in v1_hashes:
                    matched.setdefault(c, set()).add((name, w, h, rel))
            cur += 89 + nlen
        pos = t2 + 8 + t2_sz

miss_from_dodi = []
for h, hits in sorted(matched.items()):
    for nm, w, h0, rel in sorted(hits):
        if nm.upper() not in in_dodi:
            miss_from_dodi.append((h, v1_hashes[h], nm, w, h0, rel))

print(f"Matched {len(matched)} / {len(v1_hashes)} v1 hashes in STREAML5RA/B.")
print(f"Of those, MISSING from DodiRemastered\\TEXTURES.BIN: {len(miss_from_dodi)}")
for h, fn, nm, w, h0, rel in miss_from_dodi:
    print(f"  0x{h:08X} {fn:24s} -> {nm:40s} ({w}x{h0} in {rel})")
