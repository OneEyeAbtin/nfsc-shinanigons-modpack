import os, struct, re

dodi_tpk = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN'
stream   = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\TRACKS\STREAML5RA.BUN'

NAME_RE = re.compile(rb'[A-Z]{2,5}_[A-Z0-9_]{2,45}\x00')

def read_all_tpk_names(data):
    out = []
    pos = 0
    needle = b'\x04\x00\x31\x33'
    while True:
        idx = data.find(needle, pos)
        if idx == -1: break
        sz = struct.unpack_from('<I', data, idx + 4)[0]
        if 80 <= sz <= 600000 and idx + 8 + sz <= len(data):
            chunk = data[idx + 8 : idx + 8 + sz]
            # Validate it really is a TextureInfo chunk by checking for at least 1 valid texture name
            names = [m.group()[:-1].decode('ascii') for m in NAME_RE.finditer(chunk)]
            if names:
                out.append((idx, names))
        pos = idx + 4
    return out

dd = open(dodi_tpk, 'rb').read()
in_dodi = set()
for _, ns in read_all_tpk_names(dd):
    in_dodi.update(ns)
print(f'DodiRemastered exact TextureInfo names: {len(in_dodi)}')

sd = open(stream, 'rb').read()
stream_chunks = read_all_tpk_names(sd)
print(f'STREAML5RA.BUN total 0x33310004 TPKs parsed: {len(stream_chunks)}')

all_stream = set()
sidekick_tpks = []
for cpos, ns in stream_chunks:
    all_stream.update(ns)
    if any('TMOBILE' in x or 'SIDEKICK' in x for x in ns):
        sidekick_tpks.append((cpos, ns))

# 1. Print EVERY SINGLE TRN_ / TRS_ / TRT_ texture in STREAML5RA (all of them!) that is NOT in DodiRemastered!
missing_tr = sorted(x for x in all_stream if x not in in_dodi and x.startswith(('TRN_', 'TRS_', 'TRT_')))
print(f'\n=== ALL STREAML5RA TRN_/TRS_/TRT_ MISSING FROM DODIREMASTERED ({len(missing_tr)}) ===')
for x in missing_tr:
    print('  MISSING:', x)

# 2. Print ANY non-TRN texture in STREAML5RA containing SIDEWALK, CURB, MEDIAN, ROAD, PAV, ASPH, STREET, WALK, LANE, CROSSWALK, PLAZA
missing_other = sorted(x for x in all_stream if x not in in_dodi and not x.startswith(('TRN_', 'TRS_', 'TRT_')) and
                       any(k in x for k in ('SIDEWALK', 'SWLK', 'CURB', 'MEDIAN', 'ROAD', 'PAV', 'ASPH', 'CROSSWALK', 'PLAZA', 'COBBLE')))
print(f'\n=== OTHER ROAD/SIDEWALK/CURB/MEDIAN MISSING ({len(missing_other)}) ===')
for x in missing_other:
    print('  MISSING:', x)

# 3. Print ALL road/sidewalk/ground textures in the EXACT T-Mobile Sidekick 3 Fortuna TPKs!
print(f'\n=== EXACT T-MOBILE SIDEKICK 3 AREA TPKs ({len(sidekick_tpks)}) ===')
for cpos, ns in sidekick_tpks:
    tr = sorted(set(x for x in ns if x.startswith(('TRN_', 'TRS_', 'TRT_')) or any(k in x for k in ('SIDEWALK', 'CURB', 'MEDIAN', 'ROAD', 'PAV', 'ASPH', 'TMOBILE', 'SIDEKICK'))))
    print(f'  TPK @ 0x{cpos:08X} ({len(ns)} total, {len(tr)} road/sidewalk):')
    for x in tr:
        st = 'OK' if x in in_dodi else 'MISSING!!'
        print(f'    [{st:9s}] {x}')
