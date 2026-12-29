import os, re, struct

dodi = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi'
fin = r'<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered'

# Inspect XNFSModFiles.asi machine code / addresses in 0x00400000..0x00BFFFFF range
def find_nfsc_addrs(path):
    data = open(path, 'rb').read()
    # look for 32-bit LE integers in NFSC.exe .text/.rdata/.data range (0x00401000..0x00BB0000)
    # specifically near CALL/JMP/MOV patch patterns
    hits = set()
    for i in range(len(data) - 4):
        v = struct.unpack_from('<I', data, i)[0]
        if 0x00401000 <= v <= 0x00B80000:
            # check if preceded by push (0x68) or mov reg, imm (0xB8..0xBF) or c7
            if i > 0 and data[i-1] in (0x68, 0xB8, 0xB9, 0xBA, 0xBB, 0xBE, 0xBF):
                hits.add(v)
    return sorted(hits)

xnfs_addrs = find_nfsc_addrs(os.path.join(dodi, 'scripts', 'XNFSModFiles.asi'))
print('XNFSModFiles.asi candidate NFSC addrs:', [hex(x) for x in xnfs_addrs])

shdr_addrs = find_nfsc_addrs(os.path.join(dodi, 'scripts', 'XNFS-ShaderLoader-Carbon.asi'))
print('XNFS-ShaderLoader-Carbon.asi candidate NFSC addrs:', [hex(x) for x in shdr_addrs])

# Check all ASIs in DODI\scripts for overlapping addrs or GLOBALA/GLOBALB/SKY/FILTER strings
print('\n=== Checking all ASIs in DODI\\scripts ===')
for fname in sorted(os.listdir(os.path.join(dodi, 'scripts'))):
    if not fname.lower().endswith('.asi'):
        continue
    p = os.path.join(dodi, 'scripts', fname)
    data = open(p, 'rb').read()
    addrs = set(find_nfsc_addrs(p))
    overlap_mod = sorted(addrs & set(xnfs_addrs))
    overlap_shdr = sorted(addrs & set(shdr_addrs))
    has_globala = b'GLOBALA' in data.upper()
    has_globalb = b'GLOBALB' in data.upper()
    has_sky = b'IDI_SKY' in data.upper() or b'SKY_NIGHT' in data.upper()
    in_fin = os.path.exists(os.path.join(fin, 'scripts', fname))
    if overlap_mod or overlap_shdr or has_globala or has_globalb or has_sky or not in_fin:
        print(f'  {fname:30s} in_fin={str(in_fin):5s} overlap_mod={[hex(x) for x in overlap_mod]} overlap_shdr={[hex(x) for x in overlap_shdr]} globalA={has_globala} globalB={has_globalb} sky={has_sky}')
