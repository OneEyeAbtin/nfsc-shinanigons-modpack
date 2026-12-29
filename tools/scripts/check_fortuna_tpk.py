import struct, re

dodi_tpk = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN'
stream   = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\TRACKS\STREAML5RA.BUN'
NAME_RE  = re.compile(rb'[A-Z]{2,5}_[A-Z0-9_]{2,45}\x00')

dd = open(dodi_tpk, 'rb').read()
in_dodi = set()
pos = 0
while True:
    idx = dd.find(b'\x04\x00\x31\x33', pos)
    if idx == -1: break
    sz = struct.unpack_from('<I', dd, idx+4)[0]
    if 80 <= sz <= 600000 and idx+8+sz <= len(dd):
        for m in NAME_RE.finditer(dd[idx+8:idx+8+sz]):
            in_dodi.add(m.group()[:-1].decode())
    pos = idx + 4

sd = open(stream, 'rb').read()
print('=== ALL TEXTURES IN T-MOBILE SIDEKICK 3 TPK (0x0378AFE4) ===')
sz = struct.unpack_from('<I', sd, 0x0378AFE4 + 4)[0]
ns = [m.group()[:-1].decode() for m in NAME_RE.finditer(sd[0x0378AFE4+8 : 0x0378AFE4+8+sz])]
for x in sorted(set(ns)):
    st = 'OK' if x in in_dodi else 'MISS'
    print(f'  [{st:4s}] {x}')

print('\n=== ALL ROAD/SIDEWALK/CONC/PAV/CURB TEXTURES IN NEARBY FORTUNA TPKs (+-8MB of 0x0378AFE4) ===')
lo = max(0, 0x0378AFE4 - 8*1024*1024)
hi = min(len(sd), 0x0378AFE4 + 8*1024*1024)
nearby = set()
pos = lo
while pos < hi:
    idx = sd.find(b'\x04\x00\x31\x33', pos, hi)
    if idx == -1: break
    sz = struct.unpack_from('<I', sd, idx+4)[0]
    if 80 <= sz <= 600000 and idx+8+sz <= len(sd):
        for m in NAME_RE.finditer(sd[idx+8:idx+8+sz]):
            s = m.group()[:-1].decode()
            if s.startswith(('TRN_', 'TRS_', 'TRT_')) or any(k in s for k in ('SIDEWALK', 'CURB', 'MEDIAN', 'PAV', 'CONC', 'ROAD', 'ASPH', 'WALK')):
                nearby.add(s)
    pos = idx + 4
for x in sorted(nearby):
    st = 'OK' if x in in_dodi else 'MISS'
    print(f'  [{st:4s}] {x}')
