import os, struct, io
from PIL import Image

DODI_TPK = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN"
CYB_DIR  = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk"
RAW_STR  = r"<PROJECT_ROOT>\raw\Need for Speed Carbon\TRACKS\STREAML5RA.BUN"

# 1. Check disk free space
import shutil
tot, used, free = shutil.disk_usage(".")
print(f"Disk Free = {free/1e9:.2f} GB")

# 2. Check Cyberpunk physics & shader configs
for rel in [
    r"scripts\SpeedCarbonPhys.ini",
    r"scripts\NFSCarbon.WidescreenFix.ini",
    r"scripts\NFSCHDReflections.ini",
    r"scripts\NFSCMBlurControl.ini",
    r"scripts\ReShade.ini",
    r"scripts\TexWizard.json",
]:
    p = os.path.join(CYB_DIR, rel)
    print(f"\n=== CYB {rel} ===")
    if not os.path.exists(p):
        print("  [MISSING]")
        continue
    for line in open(p, 'r', errors='ignore'):
        if any(k in line for k in ('PhysicsHZ', 'SimRate', 'ImproveGamepad', 'PresetPath', 'packs', 'RoadScale', 'DisableGearChange', 'CustomUserFiles')):
            print(" ", line.strip())

# 3. Check ALL foliage/tree/bush/leaf textures in RAW STREAML5RA.BUN for exact vanilla AlphaUsage & AlphaBlend!
raw = open(RAW_STR, 'rb').read()
foliage_raw = {}
pos = 0
while True:
    t4 = raw.find(b'\x04\x00\x31\x33', pos)
    if t4 == -1: break
    sz = struct.unpack_from('<I', raw, t4+4)[0]
    if 92 <= sz <= 500000 and t4+8+sz <= len(raw):
        cur = t4 + 8
        end4 = t4 + 8 + sz
        while cur + 92 <= end4:
            nlen = raw[cur + 88]
            if nlen == 0 or cur + 89 + nlen > end4: break
            nm = raw[cur+89:cur+89+nlen].split(b'\x00', 1)[0].decode('ascii', errors='ignore')
            u = nm.upper()
            if any(k in u for k in ('TREE', 'BUSH', 'LEAF', 'LEAVES', 'HEDGE', 'FERN', 'PALM', 'PLANT', 'FLOWER', 'ROSE', 'SPRING', 'POPLAR')):
                # Check exact AlphaUsageType & AlphaBlendType bytes in Carbon TextureInfo!
                # Let's print bytes 44..72 for one sample!
                w = struct.unpack_from('<H', raw, cur+40)[0]
                h = struct.unpack_from('<H', raw, cur+42)[0]
                if u not in foliage_raw:
                    foliage_raw[u] = (w, h, raw[cur+44:cur+72].hex())
            cur += 89 + nlen
    pos = t4 + 4
print(f"\nFound {len(foliage_raw)} foliage textures in RAW STREAML5RA.BUN (sample 10):")
for k in sorted(foliage_raw)[:10]:
    print(f"  {k:40s} {foliage_raw[k][0]}x{foliage_raw[k][1]}")
