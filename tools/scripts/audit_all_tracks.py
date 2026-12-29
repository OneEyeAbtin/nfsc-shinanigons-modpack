import os, struct, re

dodi_dir = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"
dodi_tpk = os.path.join(dodi_dir, r"TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN")
tracks_dir = os.path.join(dodi_dir, "TRACKS")

NAME_RE = re.compile(rb'[A-Za-z0-9]{2,6}_[A-Za-z0-9_]{2,55}\x00')

def get_tpk_names(data):
    names = set()
    pos = 0
    while True:
        idx = data.find(b'\x04\x00\x31\x33', pos)
        if idx == -1: break
        sz = struct.unpack_from('<I', data, idx+4)[0]
        if 80 <= sz <= 800000 and idx+8+sz <= len(data):
            for m in NAME_RE.finditer(data[idx+8:idx+8+sz]):
                names.add(m.group()[:-1].decode('ascii', errors='ignore'))
        pos = idx + 4
    return names

dodi_names = get_tpk_names(open(dodi_tpk, 'rb').read())
print(f"DodiRemastered TEXTURES.BIN: {len(dodi_names)} names")

# Scan ALL .BUN / .BIN files in TRACKS (non-recursive)
all_track_names = {}
for fn in sorted(os.listdir(tracks_dir)):
    fp = os.path.join(tracks_dir, fn)
    if os.path.isfile(fp) and fn.upper().endswith(('.BUN', '.BIN')):
        data = open(fp, 'rb').read()
        ns = get_tpk_names(data)
        if ns:
            print(f"  TRACKS\\{fn:25s}: {len(ns)} unique TPK texture names")
            for n in ns:
                all_track_names.setdefault(n, []).append(fn)

# Filter for EVERY ground/road/sidewalk/curb/median/pavement/concrete/asphalt/lane/stripe/crosswalk/bridge/tunnel/ramp/parking/lot/cobble/brick/tile/dirt/gravel
print("\n=== ALL TRN_*, TRS_*, TRT_* IN TRACKS (GROUPED BY MISSING vs PRESENT) ===")
miss_trn = []
ok_trn = []
for n in sorted(all_track_names):
    nu = n.upper()
    if nu.startswith(('TRN_', 'TRS_', 'TRT_')) or any(w in nu for w in ('ROAD', 'ASPH', 'PAV', 'SIDEWALK', 'CURB', 'MEDIAN', 'CROSSWALK', 'STRIPE', 'LANE', 'COBBLE', 'CONC', 'HIGHWAY', 'HWY', 'FREEWAY', 'STREET', 'ALLEY', 'PARKING', 'TUNNEL', 'BRIDGE', 'RAMP', 'SHOULDER', 'DIVIDER', 'GUTTER', 'DRAIN', 'MANHOLE')):
        # skip pure building windows/doors/signs/props/trees
        if nu.startswith(('SGN_', 'ADS_', 'VGT_', 'SKY_', 'CAR_', 'VEH_', 'FRL_', 'ARC_WINDOW', 'ARC_DOOR', 'ARC_WALL', 'ARC_ROOF', 'ARC_SIGN', 'ARC_AWNING', 'ARC_BALCONY', 'ARC_PILLAR', 'ARC_TRIM', 'ARC_COLUMN')):
            continue
        if n in dodi_names:
            ok_trn.append(n)
        else:
            miss_trn.append(n)

print(f"\nPRESENT ({len(ok_trn)}):")
for n in ok_trn:
    if n.upper().endswith('_D') or not n.upper().endswith(('_N', '_S')):
        print(f"  [OK  ] {n}")

print(f"\nMISSING ({len(miss_trn)}):")
for n in miss_trn:
    print(f"  [MISS] {n:45s} ({','.join(all_track_names[n])})")
