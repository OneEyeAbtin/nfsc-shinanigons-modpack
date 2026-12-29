import struct, os

dodi = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi'
fin = r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered'

# 1. Check XNFSModFiles.asi entry/hook code (scan for VirtualProtect / injector addresses near strings)
for dll in ['XNFSModFiles.asi', 'XNFS-ShaderLoader-Carbon.asi']:
    data = open(os.path.join(dodi, 'scripts', dll), 'rb').read()
    # Find all references to GLOBAL\GLOBALA.BUN or D3DXCreateEffectFromFileA
    print(f'=== {dll} ({len(data)} B) ===')
    # Look for 0x006xxxxx - 0x009xxxxx addresses used in MakeCALL/MakeJMP (usually pushed or moved before a patch)
    # Print unique values in 0x00401000..0x00B80000 in .text that are NOT 0x1000xxxx
    pe_off = struct.unpack_from('<I', data, 0x3C)[0]
    num_sec = struct.unpack_from('<H', data, pe_off + 6)[0]
    opt_sz = struct.unpack_from('<H', data, pe_off + 20)[0]
    sec_off = pe_off + 24 + opt_sz
    for i in range(num_sec):
        s = sec_off + i * 40
        name = data[s:s+8].rstrip(b'\0').decode('ascii', 'ignore')
        vsize, vaddr, rsize, raddr = struct.unpack_from('<IIII', data, s + 8)
        if name == '.text':
            code = data[raddr:raddr+min(rsize, 0xA00)]
            # search for push imm32 (0x68 xx xx xx 00) where imm32 is 0x00400000..0x00B80000
            for j in range(len(code) - 5):
                if code[j] in (0x68, 0xB8, 0xB9, 0xBA, 0xBB, 0xBE, 0xBF, 0xA1, 0xA3):
                    v = struct.unpack_from('<I', code, j+1)[0]
                    if 0x00401000 <= v <= 0x00B80000:
                        print(f'  op=0x{code[j]:02X} +0x{j:04X}: 0x{v:08X}')
                if j < len(code) - 6 and code[j] == 0xC7 and code[j+1] in (0x05, 0x45, 0x85):
                    pass

# 2. Check FIN vs DODI GLOBALB.BUN chunks / sizes and InGameA.bun / ingamec.bun
for f in ['GLOBALA.BUN', 'GLOBALB.BUN', 'InGameA.bun', 'InGameB.bun', 'InGameB.lzc', 'ingamec.bun', 'GlobalMemoryFile.bin']:
    p1 = os.path.join(fin, 'GLOBAL', f)
    p2 = os.path.join(dodi, 'GLOBAL', f)
    print(f'GLOBAL\\{f:22s}: FIN={os.path.getsize(p1) if os.path.exists(p1) else -1:>10,d}  DODI={os.path.getsize(p2) if os.path.exists(p2) else -1:>10,d}')

# 3. Check what NFSCHDContentSupport.asi and NFSCImprovementMod.asi strings mention!
for dll in ['NFSCHDContentSupport.asi', 'NFSCImprovementMod.asi', 'NFSCHDVinyls.asi', 'NFSCHDReflections.asi']:
    data = open(os.path.join(dodi, 'scripts', dll), 'rb').read()
    import re
    strs = [m.group().decode('ascii','ignore') for m in re.finditer(rb'[ -~]{5,}', data)]
    hits = [s for s in strs if any(k in s.lower() for k in ['sky', 'filter', 'global', 'visual', 'treat', 'bloom', 'fog', 'sun', 'cloud', 'shader', 'rain', 'weather', 'time', 'light', 'mem', 'pool', 'tpk'])]
    print(f'\n=== {dll} relevant strings ({len(hits)}) ===')
    for h in hits[:30]:
        print('  ', h)
