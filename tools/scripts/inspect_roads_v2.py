import os, struct, zipfile, io

dodi_dir = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"
dodi_tpk = os.path.join(dodi_dir, r"TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN")
scratch = r"<SCRATCH_DIR>"

print("Scratch items:", sorted(os.listdir(scratch)))

for p in [
    os.path.join(dodi_dir, r"scripts\TexWizard.json"),
    os.path.join(dodi_dir, r"TRACKS\TexturePacks\DodiRemastered\meta.json"),
    os.path.join(dodi_dir, r"scripts\NFSCRoadReflectionControl.ini"),
]:
    if os.path.exists(p):
        print(f"\n=== {os.path.basename(p)} ===")
        with open(p, 'r', errors='ignore') as f:
            print(f.read()[:600])

v1_tpf = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\TEXTURES MOD\v1\CarbonRemasteredTextures.tpf"
v2_tpf = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\TEXTURES MOD\v2\ApexTextures.tpf"
print("\nv1:", os.path.exists(v1_tpf), os.path.getsize(v1_tpf) if os.path.exists(v1_tpf) else 0)
print("v2:", os.path.exists(v2_tpf), os.path.getsize(v2_tpf) if os.path.exists(v2_tpf) else 0)

# Inspect TPK texture names directly from DodiRemastered\TEXTURES.BIN AND compare against STREAML5RA.BUN
def parse_tpk_names(path):
    with open(path, 'rb') as f:
        data = f.read()
    # Find 0x33310002 (TextureInfo table) inside 0x33310004
    names = {}
    pos = 0
    while True:
        idx = data.find(b'\x02\x00\x31\x33', pos)
        if idx == -1:
            break
        sz = struct.unpack_from('<I', data, idx + 4)[0]
        if sz < 200 or idx + 8 + sz > len(data):
            pos = idx + 4
            continue
        # Parse variable-length Carbon TextureInfo entries
        cur = idx + 8
        end = idx + 8 + sz
        while cur + 89 <= end:
            binkey = struct.unpack_from('<I', data, cur + 12)[0]
            doff = struct.unpack_from('<I', data, cur + 32)[0]
            dsz = struct.unpack_from('<I', data, cur + 40)[0]
            w = struct.unpack_from('<H', data, cur + 60)[0]
            h = struct.unpack_from('<H', data, cur + 62)[0]
            nlen = data[cur + 88]
            if nlen == 0 or cur + 89 + nlen > end:
                break
            raw_name = data[cur + 89 : cur + 89 + nlen]
            name = raw_name.split(b'\x00', 1)[0].decode('latin1', errors='replace')
            # advance: 89 + nlen (already padded in Carbon TPK? Let's check!)
            # Actually check where next entry starts
            names[name] = (binkey, w, h, dsz, cur)
            cur += 89 + nlen
        pos = idx + 8 + sz
    return names

dodi_names = parse_tpk_names(dodi_tpk)
print(f"\nParsed {len(dodi_names)} names from DodiRemastered\\TEXTURES.BIN")
for k in sorted(dodi_names):
    if any(x in k.upper() for x in ['SIDEWALK', 'PAV', 'CONC', 'CURB', 'COBBLE', 'ROAD', 'ASPH', 'STAIRS', 'TRIM', 'BRICK']):
        bk, w, h, dsz, _ = dodi_names[k]
        print(f"  {k:45s} 0x{bk:08X} {w}x{h} {dsz}")
