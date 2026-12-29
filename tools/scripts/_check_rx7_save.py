import struct, os, re

def bin_hash(s):
    h = 0xFFFFFFFF
    for c in s.encode('ascii'): h = (h * 33 + c) & 0xFFFFFFFF
    return h

def vlt_hash(s):
    b = s.encode('ascii')
    length = len(b); a = b_ = 0x9e3779b9; c = 0xabcdef00; i = 0
    while length >= 12:
        a=(a+struct.unpack_from('<I',b,i)[0])&0xFFFFFFFF; b_=(b_+struct.unpack_from('<I',b,i+4)[0])&0xFFFFFFFF; c=(c+struct.unpack_from('<I',b,i+8)[0])&0xFFFFFFFF
        a=(a-b_-c)&0xFFFFFFFF; a^=(c>>13); b_=(b_-c-a)&0xFFFFFFFF; b_^=((a<<8)&0xFFFFFFFF); c=(c-a-b_)&0xFFFFFFFF; c^=(b_>>13)
        a=(a-b_-c)&0xFFFFFFFF; a^=(c>>12); b_=(b_-c-a)&0xFFFFFFFF; b_^=((a<<16)&0xFFFFFFFF); c=(c-a-b_)&0xFFFFFFFF; c^=(b_>>5)
        a=(a-b_-c)&0xFFFFFFFF; a^=(c>>3);  b_=(b_-c-a)&0xFFFFFFFF; b_^=((a<<10)&0xFFFFFFFF); c=(c-a-b_)&0xFFFFFFFF; c^=(b_>>15)
        i+=12; length-=12
    c=(c+len(b))&0xFFFFFFFF; rem=b[i:]
    if len(rem)>=11: c=(c+(rem[10]<<24))&0xFFFFFFFF
    if len(rem)>=10: c=(c+(rem[9]<<16))&0xFFFFFFFF
    if len(rem)>=9:  c=(c+(rem[8]<<8))&0xFFFFFFFF
    if len(rem)>=8:  b_=(b_+(rem[7]<<24))&0xFFFFFFFF
    if len(rem)>=7:  b_=(b_+(rem[6]<<16))&0xFFFFFFFF
    if len(rem)>=6:  b_=(b_+(rem[5]<<8))&0xFFFFFFFF
    if len(rem)>=5:  b_=(b_+rem[4])&0xFFFFFFFF
    if len(rem)>=4:  a=(a+(rem[3]<<24))&0xFFFFFFFF
    if len(rem)>=3:  a=(a+(rem[2]<<16))&0xFFFFFFFF
    if len(rem)>=2:  a=(a+(rem[1]<<8))&0xFFFFFFFF
    if len(rem)>=1:  a=(a+rem[0])&0xFFFFFFFF
    a=(a-b_-c)&0xFFFFFFFF; a^=(c>>13); b_=(b_-c-a)&0xFFFFFFFF; b_^=((a<<8)&0xFFFFFFFF); c=(c-a-b_)&0xFFFFFFFF; c^=(b_>>13)
    a=(a-b_-c)&0xFFFFFFFF; a^=(c>>12); b_=(b_-c-a)&0xFFFFFFFF; b_^=((a<<16)&0xFFFFFFFF); c=(c-a-b_)&0xFFFFFFFF; c^=(b_>>5)
    a=(a-b_-c)&0xFFFFFFFF; a^=(c>>3);  b_=(b_-c-a)&0xFFFFFFFF; b_^=((a<<10)&0xFFFFFFFF); c=(c-a-b_)&0xFFFFFFFF; c^=(b_>>15)
    return c

known = {vlt_hash(c): c for c in [
    'rx7','rx7rz','supra','slr','rx8','regera','agera','terzo','m3gtr12','skyliner32',
    'shelby500','128i','bmwm3e92','bmwm3gtre46','r8','zonda','veyron','r8lms','corvettez06',
    'mustanggt','camaro','charger69','db9','clk500','brera','350z','skyline','lancerevo9',
    'gallardo','murcielago','mx5miata','nsx','integratyper','2000gtr','bmwm3csl'
]}

root = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\save\NFS Carbon'
for sname in sorted(os.listdir(root)):
    sdir = os.path.join(root, sname)
    sp = os.path.join(sdir, sname)
    if not os.path.isfile(sp): continue
    d = open(sp, 'rb').read()
    ct0 = d.find(struct.pack('<I', 0x12345678))
    print(f'\n=== SAVE {sname} (CarTable[0] @ {hex(ct0)}, mtime={os.path.getmtime(sp):.0f}) ===')
    if ct0 == -1: continue
    used = 0; addons = []
    rx7_custs = []
    for i in range(200):
        off = ct0 + i * 0x14
        h, fe, veh, fb, tail = struct.unpack_from('<5I', d, off)
        if h != 0xFFFFFFFF and fb != 0:
            used += 1
            if (fb & 0x02) != 0:
                cname = known.get(veh, hex(veh))
                print(f'  CAREER [{i:3d}]: Handle=0x{h:08X} Car={cname:14s} Filter=0x{fb:08X} CustIdx={tail&0xFF} CarIdx={(tail>>8)&0xFF}')
                if cname in ('rx7', 'rx7rz'): rx7_custs.append((cname, tail & 0xFF))
            if (fb & 0x01) != 0 and veh in known and known[veh] in ('regera','agera','terzo','rx7rz','m3gtr12','skyliner32','shelby500','128i','veyron','r8lms','nsx','2000gtr','bmwm3csl'):
                addons.append(known[veh])
    print(f'  Total used={used}/200, sample stock addons={addons}')

    pr_dir = os.path.join(sdir, 'Presets')
    if os.path.isdir(pr_dir):
        for cname, cidx in rx7_custs:
            pf = os.path.join(pr_dir, f'{cidx:02d}.bin')
            if os.path.isfile(pf):
                pd = open(pf, 'rb').read()
                strs = [m.decode() for m in re.findall(rb'[A-Za-z0-9_]{3,32}', pd[:0x80])]
                # Check part slots (Presitter saves PresetRide struct: 0x00..0x28 header, 0x28..0x48 model, 0x48..0x68 name, then uint32 part hashes!)
                print(f'  Preset {cidx:02d}.bin ({cname}): len={len(pd)}, strs={strs}')
                # Dump all uint32s from 0x60..0x200 that are non-zero!
                h_rx7w = bin_hash('RX7_WHEEL')
                h_rx7t = bin_hash('RX7_KIT00_FRONT_TIRE')
                print(f'    RX7_WHEEL=0x{h_rx7w:08X} in preset: {struct.pack("<I", h_rx7w) in pd}')
                print(f'    RX7_KIT00_FRONT_TIRE=0x{h_rx7t:08X} in preset: {struct.pack("<I", h_rx7t) in pd}')
                # Dump offsets of every non-zero uint32 in 0x68..0x260
                nz = [(hex(o), hex(struct.unpack_from('<I', pd, o)[0])) for o in range(0x68, min(len(pd), 0x260), 4) if struct.unpack_from('<I', pd, o)[0] != 0]
                print(f'    non-zero part hashes ({len(nz)}): {nz[:25]}')
