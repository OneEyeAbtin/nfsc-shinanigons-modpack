import os, hashlib, struct

fin = r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered'
dodi = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi'

# 1. Check which sky variant is active in FIN\mods\WorldFiltersAndSky-Xan1242.bun
def md5(p): return hashlib.md5(open(p,'rb').read()).hexdigest()
print('=== WFS variants MD5 ===')
for rel in [
    r'mods\WorldFiltersAndSky-Xan1242.bun',
    r'mods\WorldFiltersAndSky-Xan1242.bun.bak',
    r'mods\Cloudy Sky\WorldFiltersAndSky-Xan1242.bun',
    r'mods\Day Sky\WorldFiltersAndSky-Xan1242.bun',
    r'mods\Night Sky\WorldFiltersAndSky-Xan1242.bun',
]:
    p = os.path.join(fin, rel)
    print(f'  {rel:55s} {os.path.getsize(p):10,d} {md5(p)}')

# 2. Check ALL 32-bit addresses in XNFSModFiles.asi and XNFS-ShaderLoader-Carbon.asi (including memory writes/patches)
for dll in ['XNFSModFiles.asi', 'XNFS-ShaderLoader-Carbon.asi']:
    p = os.path.join(dodi, 'scripts', dll)
    data = open(p, 'rb').read()
    # Find PE .text section
    pe_off = struct.unpack_from('<I', data, 0x3C)[0]
    num_sec = struct.unpack_from('<H', data, pe_off + 6)[0]
    opt_sz = struct.unpack_from('<H', data, pe_off + 20)[0]
    sec_off = pe_off + 24 + opt_sz
    for i in range(num_sec):
        s = sec_off + i * 40
        name = data[s:s+8].rstrip(b'\0').decode('ascii', 'ignore')
        vsize, vaddr, rsize, raddr = struct.unpack_from('<IIII', data, s + 8)
        if name == '.text':
            code = data[raddr:raddr+rsize]
            print(f'\n=== {dll} .text (raddr=0x{raddr:X}, len={rsize}) NFSC addr constants ===')
            found = []
            for j in range(0, len(code) - 4):
                v = struct.unpack_from('<I', code, j)[0]
                if 0x00400000 <= v <= 0x00C00000:
                    found.append((j, hex(v), code[max(0,j-4):min(len(code),j+8)].hex()))
            for off, addr, ctx in found:
                print(f'  +0x{off:04X}: {addr}  ctx={ctx}')

# 3. Check RESHADE_V1.ini active techniques!
print('\n=== RESHADE_V1.ini Techniques ===')
for line in open(os.path.join(dodi, 'RESHADE_V1.ini'), encoding='utf-8', errors='ignore'):
    if line.startswith('Techniques=') or line.startswith('TechniqueSorting=') or line.startswith('PreprocessorDefinitions='):
        print(' ', line.strip()[:300])
