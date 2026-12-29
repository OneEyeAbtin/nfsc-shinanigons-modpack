import os, struct

root = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi'
cars_dir = os.path.join(root, 'CARS')

print('=== SCANNING ALL CARS FOR TPK STRUCTURE & ALIGNMENT & GEOMETRY STRUCTURE ===')
for name in sorted(os.listdir(cars_dir)):
    cp = os.path.join(cars_dir, name)
    if not os.path.isdir(cp): continue
    # 1. Check TEXTURES.BIN
    tp = os.path.join(cp, 'TEXTURES.BIN')
    if os.path.isfile(tp) and os.path.getsize(tp) > 64:
        d = open(tp, 'rb').read()
        has_b332 = False
        unaligned = 0
        bad_magic = 0
        csz_gt_rsz = 0
        n_ent = 0
        p = 8
        while p + 8 <= len(d):
            id1, sz1 = struct.unpack_from('<II', d, p)
            if p + 8 + sz1 > len(d):
                print(f'  [TPK CORRUPT TOP] {name:16s} @ {p} id=0x{id1:08X} sz={sz1}')
                break
            if id1 == 0xB3320000: has_b332 = True
            if id1 == 0xB3310000:
                p2 = p + 8
                e2 = p2 + sz1
                while p2 + 8 <= e2:
                    id2, sz2 = struct.unpack_from('<II', d, p2)
                    if id2 == 0x33310003:
                        n_ent = sz2 // 24
                        for i in range(n_ent):
                            h, off, csz2, rsz2, u1, u2 = struct.unpack_from('<6I', d, p2+8+i*24)
                            if off % 16 != 0: unaligned += 1
                            if off + 4 > len(d) or d[off:off+4] != b'\x22\x11\x44\x55': bad_magic += 1
                            else:
                                magic2 = d[off+24:off+28]
                                if magic2 not in (b'JDLZ', b'HUFF', b'RAWW', b'COMP'):
                                    bad_magic += 1
                            if csz2 > rsz2 + 64: csz_gt_rsz += 1
                    p2 += 8 + sz2
            p += 8 + sz1
        if not has_b332 or unaligned or bad_magic or csz_gt_rsz:
            print(f'  [TPK ANOMALY] {name:16s}: has_0xB332={has_b332} entries={n_ent} unaligned={unaligned} bad_magic={bad_magic} csz>rsz={csz_gt_rsz}')

    # 2. Check GEOMETRY.BIN 0x00134004 offset table!
    gp = os.path.join(cp, 'GEOMETRY.BIN')
    if os.path.isfile(gp) and os.path.getsize(gp) > 64:
        d = open(gp, 'rb').read()
        top_id = struct.unpack_from('<I', d, 0)[0]
        if top_id != 0x80134000:
            print(f'  [GEO BAD MAGIC] {name:16s}: 0x{top_id:08X}')
            continue
        p = 8
        found_004 = False
        while p + 8 <= len(d):
            id1, sz1 = struct.unpack_from('<II', d, p)
            if id1 == 0x80134001:
                p2 = p + 8
                e2 = p2 + sz1
                while p2 + 8 <= e2:
                    id2, sz2 = struct.unpack_from('<II', d, p2)
                    if id2 == 0x00134004:
                        found_004 = True
                        n_ent = sz2 // 24
                        oob, badm, unal, csz_gt = 0, 0, 0, 0
                        for i in range(n_ent):
                            h, off, csz2, rsz2, u1, u2 = struct.unpack_from('<6I', d, p2+8+i*24)
                            if off + csz2 > len(d): oob += 1
                            elif d[off:off+4] != b'\x22\x11\x44\x55': badm += 1
                            if off % 16 != 0: unal += 1
                            if csz2 > rsz2 + 64: csz_gt += 1
                        if oob or badm or unal or csz_gt:
                            print(f'  [GEO ANOMALY] {name:16s}: solids={n_ent} oob={oob} bad_magic={badm} unaligned={unal} csz>rsz={csz_gt}')
                    p2 += 8 + sz2
                break
            if p + 8 + sz1 > len(d): break
            p += 8 + sz1
        if not found_004:
            has_raw = (d.find(b'\x10\x40\x13\x80') != -1)
            print(f'  [GEO NO-004]  {name:16s}: size={len(d)} has_0x80134010={has_raw}')
