import os, struct, zlib

raw_stream = r"<PROJECT_ROOT>\raw\Need for Speed Carbon\TRACKS\STREAML5RA.BUN"
v2_dir = r"<SCRATCH_DIR>\tpf_v2_extracted"

unmatched = {0x15F38BF6, 0x4253C930, 0x570B1E94, 0xAD91F2FA, 0xC7335BA3, 0xD256E057, 0xE19B4A69, 0xE77209AA, 0xE948EEB2}
data = open(raw_stream, 'rb').read()
n = len(data)

# Check why those 9 didn't match: check ALL DXT1/DXT5/A8R8G8B8 sizes AND check STREAML5RB.BUN + GLOBALB.LZC
for label, path in [
    ("STREAML5RA", raw_stream),
    ("STREAML5RB", r"<PROJECT_ROOT>\raw\Need for Speed Carbon\TRACKS\STREAML5RB.BUN"),
]:
    buf_all = open(path, 'rb').read()
    nn = len(buf_all)
    pos = 0
    while True:
        t4 = buf_all.find(b'\x04\x00\x31\x33', pos)
        if t4 == -1: break
        t4_sz = struct.unpack_from('<I', buf_all, t4 + 4)[0]
        if t4_sz < 92 or t4_sz > 500000 or t4 + 8 + t4_sz > nn:
            pos = t4 + 4
            continue
        t2 = buf_all.find(b'\x02\x00\x32\x33', t4 + 8 + t4_sz, min(nn, t4 + 8 + t4_sz + 100000))
        if t2 == -1:
            pos = t4 + 4
            continue
        t2_sz = struct.unpack_from('<I', buf_all, t2 + 4)[0]
        p_start = t2 + 8
        while p_start < t2 + 8 + min(t2_sz, 256) and buf_all[p_start:p_start+4] == b'\x11\x11\x11\x11':
            p_start += 4
        cur = t4 + 8
        end4 = t4 + 8 + t4_sz
        while cur + 92 <= end4:
            nlen = buf_all[cur + 88]
            if nlen == 0 or cur + 89 + nlen > end4:
                break
            name = buf_all[cur + 89 : cur + 89 + nlen].split(b'\x00', 1)[0].decode('ascii', errors='ignore')
            doff = struct.unpack_from('<I', buf_all, cur + 20)[0]
            dsz  = struct.unpack_from('<I', buf_all, cur + 28)[0]
            m0   = struct.unpack_from('<I', buf_all, cur + 36)[0]
            w    = struct.unpack_from('<H', buf_all, cur + 40)[0]
            h    = struct.unpack_from('<H', buf_all, cur + 42)[0]
            # Test m0, w*h, w*h//2, dsz
            for sz_try in set([m0, w*h, w*h//2, dsz]):
                if sz_try > 0 and p_start + doff + sz_try <= t2 + 8 + t2_sz:
                    b = buf_all[p_start + doff : p_start + doff + sz_try]
                    c = (~zlib.crc32(b)) & 0xFFFFFFFF
                    if c in unmatched:
                        print(f"  MATCH [{label}] 0x{c:08X} -> {name} ({w}x{h} sz={sz_try} m0={m0})")
            cur += 89 + nlen
        pos = t2 + 8 + t2_sz

# Also check EVERY single TRN_ / TRS_ / TRT_ / ARC_CONCRETE_PAVEMENT / ARC_CONCRETE_YELLOWCURB / SIDEWALK texture in STREAML5RA
# grouped by type!
print("\n=== ALL ROAD / SIDEWALK / CURB / PAVEMENT / INTERSECTION / COBBLE _D TEXTURES IN STREAML5RA ===")
found_names = {}
pos = 0
while True:
    t4 = data.find(b'\x04\x00\x31\x33', pos)
    if t4 == -1: break
    t4_sz = struct.unpack_from('<I', data, t4 + 4)[0]
    if t4_sz < 92 or t4_sz > 500000 or t4 + 8 + t4_sz > n:
        pos = t4 + 4
        continue
    cur = t4 + 8
    end4 = t4 + 8 + t4_sz
    while cur + 92 <= end4:
        nlen = data[cur + 88]
        if nlen == 0 or cur + 89 + nlen > end4:
            break
        name = data[cur + 89 : cur + 89 + nlen].split(b'\x00', 1)[0].decode('ascii', errors='ignore')
        w = struct.unpack_from('<H', data, cur + 40)[0]
        h = struct.unpack_from('<H', data, cur + 42)[0]
        m0 = struct.unpack_from('<I', data, cur + 36)[0]
        found_names[name] = (w, h, m0)
        cur += 89 + nlen
    pos = t4 + 8 + t4_sz

for nm in sorted(found_names):
    nu = nm.upper()
    if (nu.startswith(('TRN_', 'TRS_', 'TRT_')) and any(k in nu for k in ('PAV', 'CONC', 'SIDEWALK', 'COBBLE', 'TILE', 'MEDIAN', 'ROAD', 'DRIFT', 'GRUNGE', 'STONE', 'BRICK'))) \
       or any(k in nu for k in ('SIDEWALK', 'CURB', 'PAVEMENT', 'PARKINGLOT', 'STAIRS_CONCRETE', 'CONCRETE_STAIR', 'BARRIERCONCRETE', 'BARRIER_CONCRETE', 'FWYBARRIER', 'OVERPASS_CONCRETE')):
        w, h, m0 = found_names[nm]
        comp = "DXT5" if m0 >= w*h else "DXT1"
        print(f"  {nm:42s} {w:4d}x{h:<4d} {comp}")
