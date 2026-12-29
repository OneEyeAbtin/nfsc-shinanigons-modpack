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

# Check what 0xF2F9700E is (could it be R8_* or REGERA_* or something from finilized?)
candidates = []
for pfx in ['', 'R8_', 'REGERA_', 'AGERA_', 'CCX_', 'TERZO_', 'GALLARDO_', 'MURCIELAGO_', 'MURCIELAGO640_', 'CAR_', 'DUMMY_']:
    for mid in ['', 'KIT00_', 'KIT01_', 'KITW01_', 'STYLE01_']:
        for suf in ['SKIN1', 'SKIN2', 'SKIN3', 'SKIN4', 'DECAL', 'VINYL', 'MISC', 'MISC_N', 'BADGING', 'BADGING_N',
                    'INTERIOR', 'INTERIOR_N', 'WHEEL', 'WHEEL_N', 'TIRE', 'TIRE_N', 'BRAKEDISC', 'CALIPER',
                    'HEADLIGHT', 'HEADLIGHT_ON', 'HEADLIGHT_OFF', 'HEADLIGHT_GLASS', 'HEADLIGHT_GLASS_ON',
                    'BRAKELIGHT', 'BRAKELIGHT_ON', 'BRAKELIGHT_OFF', 'BRAKELIGHT_GLASS', 'BRAKELIGHT_GLASS_ON',
                    'TAILLIGHT', 'TAILLIGHT_ON', 'TAILLIGHT_GLASS', 'ENGINE', 'GRILLE', 'CARBON', 'CARBONFIBRE',
                    'CARBONFIBER', 'CARBON_N', 'LICENSEPLATE', 'PLATE', 'WINDOW', 'WINDOW_FRONT', 'GLASS',
                    'SPOILER', 'EXHAUST', 'ROTOR', 'BRAKE', 'DISC', 'EMBLEM', 'LOGO', 'SWATCH', 'SWATCHES',
                    'UNDERBODY', 'CARBOTTOM', 'DOORLINE', 'DOORLINE_N', 'RADIATOR', 'INTERCOOLER', 'DRIVER']:
            w = pfx + mid + suf
            if bhash(w) in (0xF2F9700E, 0x000BCBBF, 0x01F40B32, 0x02B52399, 0x267D188C, 0x3617DCFC, 0xA532FC46, 0xA7E6EA53, 0xD947F346, 0xF68EF19F):
                print(f'HASH MATCH: 0x{bhash(w):08X} = {w}')

# Also inspect ALL texture names inside finilized\CARS\R8\TEXTURES.BIN and our CARS\REGERA\TEXTURES.BIN and CARS\TERZO\TEXTURES.BIN!
def dump_streamed_tpk_names(path, label):
    d = open(path, 'rb').read()
    print(f'\n=== {label} ({len(d)} B) ===')
    p = 8
    while p + 8 <= len(d):
        id1, sz1 = struct.unpack_from('<II', d, p)
        if id1 == 0xB3310000:
            p2, e2 = p + 8, p + 8 + sz1
            while p2 + 8 <= e2:
                id2, sz2 = struct.unpack_from('<II', d, p2)
                if id2 == 0x33310003:
                    for i in range(sz2 // 24):
                        h, off, csz, rsz, u1, u2 = struct.unpack_from('<6I', d, p2+8+i*24)
                        # Decompress first 0x55441122 block at off
                        magic, osz, isz, ooff, _, _ = struct.unpack_from('<6I', d, off)
                        dec = jdlz_decompress(d[off+24:off+isz])
                        # In streamed TPK, the 148-byte TextureInfo is at the END of the decompressed block (or start)!
                        # Actually let's check both ends of dec for ASCII texture name
                        names = re.findall(rb'[A-Za-z][A-Za-z0-9_]{3,35}', dec[-256:] + dec[:256])
                        # Check for exact hash match among found strings
                        matched = [n.decode() for n in names if bhash(n.decode()) == h]
                        print(f'  [{i:2d}] 0x{h:08X} off={off:7d} csz={csz:7d} rsz={rsz:7d} dec={len(dec) if dec else 0:7d} names={matched or [n.decode() for n in names[:3]]}')
                p2 += 8 + sz2
            break
        if p + 8 + sz1 > len(d): break
        p += 8 + sz1

dump_streamed_tpk_names(r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\CARS\R8\TEXTURES.BIN', 'finilized R8 TEX')
dump_streamed_tpk_names(os.path.join(cars_dir, 'REGERA', 'TEXTURES.BIN'), 'Dodi REGERA TEX')
dump_streamed_tpk_names(os.path.join(cars_dir, 'TERZO', 'TEXTURES.BIN'), 'Dodi TERZO TEX')
dump_streamed_tpk_names(os.path.join(cars_dir, 'CMWDIABLO', 'TEXTURES.BIN'), 'Dodi CMWDIABLO TEX')
dump_streamed_tpk_names(os.path.join(cars_dir, 'RR3COUNTACH', 'TEXTURES.BIN'), 'Dodi RR3COUNTACH TEX')
dump_streamed_tpk_names(os.path.join(cars_dir, 'S2UREVENTON', 'TEXTURES.BIN'), 'Dodi S2UREVENTON TEX')
