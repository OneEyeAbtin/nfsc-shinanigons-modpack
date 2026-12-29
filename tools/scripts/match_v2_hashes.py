import os, struct, zlib

raw_stream = r"<PROJECT_ROOT>\raw\Need for Speed Carbon\TRACKS\STREAML5RA.BUN"
v2_dir = r"<SCRATCH_DIR>\tpf_v2_extracted"

v2_hashes = {}
with open(os.path.join(v2_dir, "texmod.def"), "r") as f:
    for line in f:
        if '|' in line:
            h_str, fn = line.split('|', 1)
            v2_hashes[int(h_str, 16)] = fn.strip()

# TexMod's exact CRC32: polynomial 0xEDB88320, init 0xFFFFFFFF, NO final XOR (or final XOR? Check!)
# Wait: TexMod ALSO hashes D3D9 pitch*height or mip0 for DXT1 (w*h//2), DXT5 (w*h), A8R8G8B8 (w*h*4)!
# Wait: in Carbon TPK, where does doff start in 0x33320002?
# In Carbon TPK, 0x33320002 starts with 0x11111111 padding to 128-byte boundary (relative to file or chunk? Usually right after padding)!
# WAIT: Why did our first script only scan 346 TPKs when STREAML5RA has 621 TPKs?
# Because 0xB3300000 is the outer container, and 0x33310004 can be inside compressed or nested chunks, OR tpk_sz was nested!
# Even simpler: search EVERY 0x33310004 and pair it with the IMMEDIATELY FOLLOWING 0x33320002!

data = open(raw_stream, 'rb').read()
n = len(data)
matched = {}
seen_tpks = 0

pos = 0
while True:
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
    seen_tpks += 1
    t2_sz = struct.unpack_from('<I', data, t2 + 4)[0]
    # Skip leading 0x11 bytes in 0x33320002 (NOT necessarily 4-byte aligned, check exact first non-0x11 byte? No, 4-byte 0x11111111!)
    p_start = t2 + 8
    while p_start < t2 + 8 + min(t2_sz, 256) and data[p_start:p_start+4] == b'\x11\x11\x11\x11':
        p_start += 4
    # In Carbon, p_start is actually 128-byte aligned inside 0x33320002 (or right after the 0x11111111 padding + 0x00000000? Let's check!)
    if seen_tpks == 1:
        print("First 0x33320002 padding end offset from t2+8:", p_start - (t2+8), "next 16 bytes:", data[p_start:p_start+16].hex())

    cur = t4 + 8
    end4 = t4 + 8 + t4_sz
    while cur + 92 <= end4:
        nlen = data[cur + 88]
        if nlen == 0 or cur + 89 + nlen > end4:
            break
        name = data[cur + 89 : cur + 89 + nlen].split(b'\x00', 1)[0].decode('ascii', errors='ignore')
        doff = struct.unpack_from('<I', data, cur + 20)[0]
        dsz  = struct.unpack_from('<I', data, cur + 28)[0]
        m0   = struct.unpack_from('<I', data, cur + 36)[0]
        w    = struct.unpack_from('<H', data, cur + 40)[0]
        h    = struct.unpack_from('<H', data, cur + 42)[0]
        if m0 > 0 and p_start + doff + m0 <= t2 + 8 + t2_sz:
            buf = data[p_start + doff : p_start + doff + m0]
            c_std = zlib.crc32(buf) & 0xFFFFFFFF
            c_tm  = (~c_std) & 0xFFFFFFFF
            if c_std in v2_hashes:
                matched.setdefault(c_std, set()).add((name, w, h, 'm0', 'std'))
            if c_tm in v2_hashes:
                matched.setdefault(c_tm, set()).add((name, w, h, 'm0', 'tm'))
        cur += 89 + nlen
    pos = t2 + 8 + t2_sz

print(f"\nScanned {seen_tpks} TPKs. Matched {len(matched)} / {len(v2_hashes)} ApexTextures.tpf (v2) hashes!")
for h in sorted(v2_hashes):
    fn = v2_hashes[h]
    hits = sorted(matched.get(h, []))
    if hits:
        print(f"  0x{h:08X} {fn:24s} -> " + ", ".join(f"{nm} ({w}x{h0} {tg}/{md})" for nm,w,h0,tg,md in hits))
    else:
        print(f"  0x{h:08X} {fn:24s} -> [UNMATCHED]")
