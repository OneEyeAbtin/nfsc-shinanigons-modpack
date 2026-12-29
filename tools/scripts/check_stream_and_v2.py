import os, struct, zipfile, io
from PIL import Image

# 1. Check raw vs finilized STREAML5RA.BUN road textures (format, alpha, size)
def dump_sample_from_stream(stream_path, label, target_names):
    print(f"\n=== {label}: {os.path.basename(stream_path)} ({os.path.getsize(stream_path)/1e6:.1f} MB) ===")
    data = open(stream_path, 'rb').read()
    found = {}
    for name in target_names:
        needle = name.encode('ascii') + b'\x00'
        pos = data.find(needle)
        if pos == -1:
            print(f"  {name:36s}: NOT FOUND")
            continue
        # TextureInfo starts at pos - 89
        base = pos - 89
        binkey = struct.unpack_from('<I', data, base + 12)[0]
        doff   = struct.unpack_from('<I', data, base + 32)[0]
        dsz    = struct.unpack_from('<I', data, base + 40)[0]
        w      = struct.unpack_from('<H', data, base + 60)[0]
        h      = struct.unpack_from('<H', data, base + 62)[0]
        mips   = data[base + 66]
        ause   = data[base + 68]
        abld   = data[base + 69]
        # Find 0x33310005 (compression/D3DFormat table) or 0x33320002 (pixel data) in same TPK
        # Find preceding 0x33310004
        t4 = data.rfind(b'\x04\x00\x31\x33', max(0, base - 200000), base)
        t5 = data.find(b'\x05\x00\x31\x33', base, min(len(data), base + 200000))
        t2 = data.find(b'\x02\x00\x32\x33', base, min(len(data), base + 500000))
        # Inspect DXT header or just check bytes-per-pixel
        bpp_ratio = dsz / max(1, w * h)
        comp_guess = "DXT5/8bpp" if bpp_ratio > 0.85 else "DXT1/4bpp"
        # Check alpha if DXT5 (first 8 bytes of every 16-byte block: alpha0, alpha1)
        alpha_info = ""
        if t2 != -1 and bpp_ratio > 0.85:
            # 0x33320002 chunk header (8 bytes) + padding to 128 bytes! Actually let's check first 0x100 bytes after t2
            # Data starts after 0x11111111 padding inside 0x33320002
            p_start = t2 + 8
            while p_start < t2 + 256 and data[p_start:p_start+4] == b'\x11\x11\x11\x11':
                p_start += 4
            pix = data[p_start + doff : p_start + doff + min(dsz, 16*2048)]
            if len(pix) >= 16:
                a0s = [pix[i] for i in range(0, len(pix), 16)]
                a1s = [pix[i+1] for i in range(0, len(pix), 16)]
                alpha_info = f" a0=({min(a0s)}..{max(a0s)}, avg={sum(a0s)/len(a0s):.1f}) a1=({min(a1s)}..{max(a1s)}, avg={sum(a1s)/len(a1s):.1f})"
        print(f"  {name:36s}: {w:4d}x{h:<4d} mips={mips:2d} dsz={dsz:7d} ({comp_guess}) aUse={ause} aBld={abld}{alpha_info}")

targets = [
    "TRN_PAVA_WD_01_D", "TRN_PAVA_WL_01_D", "TRN_PAVA_YL_01_D", "TRN_PAVB_WD_01_D",
    "TRN_CONCRETEHORIZCUT_WD_01_D", "TRN_CONCRETEHORIZCUT_WL_01_D", "TRN_CONCRETEHORIZCUT_YDIAL_01_D",
    "TRN_SIDEWALK_CLEAN_01_D", "TRN_SIDEWALKB_01_D", "ARC_CONCRETE_PAVEMENT_01_D", "ARC_CONCRETE_YELLOWCURB_01_D",
    "TRS_PAVA_INT_01_D", "TRS_COBBLESTONE_01_D"
]
dump_sample_from_stream(r"<PROJECT_ROOT>\raw\Need for Speed Carbon\TRACKS\STREAML5RA.BUN", "RAW", targets)
dump_sample_from_stream(r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\TRACKS\STREAML5RA.BUN", "FINILIZED (DODI)", targets)

# 2. Check ApexTextures.tpf (v2) contents count & texmod.def
v2_tpf = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\TEXTURES MOD\v2\ApexTextures.tpf"
with open(v2_tpf, 'rb') as f:
    raw = bytearray(f.read())
# XOR with 0x3FA43FA4 (little-endian: A4 3F A4 3F) using fast int/bytes trick
key = b'\xA4\x3F' * (len(raw) // 2 + 1)
# Python 3 fast XOR via int.from_bytes
n = len(raw)
dec = (int.from_bytes(raw, 'little') ^ int.from_bytes(key[:n], 'little')).to_bytes(n, 'little')
zf = zipfile.ZipFile(io.BytesIO(dec))
# TexMod TPF password
pwd = b'\x73\x2A\x63\x7D\x5F\x0A\xA6\xBD\x7D\x65\x7E\x67\x61\x2A\x7F\x7F\x74\x61\x67\x5B\x60\x70\x45\x74\x5C\x22\x74\x5D\x6E\x6A\x73\x41\x77\x6E\x46\x47\x77\x49\x0C\x4B\x46\x6F'
print(f"\n=== ApexTextures.tpf (v2): {len(zf.namelist())} files ===")
# Check texmod.def
for nm in zf.namelist():
    if nm.lower().endswith('.def') or nm.lower().endswith('.txt'):
        txt = zf.read(nm, pwd=pwd).decode('latin1', errors='ignore')
        lines = [l.strip() for l in txt.splitlines() if l.strip()]
        print(f"  {nm}: {len(lines)} lines, first 5:", lines[:5])
