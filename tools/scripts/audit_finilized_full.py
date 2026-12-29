import os, hashlib

FIN  = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered"
RAW  = r"<PROJECT_ROOT>\raw\Need for Speed Carbon"
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"

def md5_file(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()

def walk_rel(root):
    res = {}
    for dp, dns, fns in os.walk(root):
        for fn in fns:
            fp = os.path.join(dp, fn)
            rel = os.path.relpath(fp, root)
            res[rel.lower()] = (rel, fp, os.path.getsize(fp))
    return res

fin_f  = walk_rel(FIN)
raw_f  = walk_rel(RAW)
dodi_f = walk_rel(DODI)

print(f"File counts: FIN={len(fin_f)}, RAW={len(raw_f)}, DODI={len(dodi_f)}")

# Top-level items in FIN
print("\n=== TOP-LEVEL ITEMS IN FINILIZED ===")
for name in sorted(os.listdir(FIN)):
    fp = os.path.join(FIN, name)
    if os.path.isdir(fp):
        cnt = sum(len(fs) for _, _, fs in os.walk(fp))
        tot = sum(os.path.getsize(os.path.join(dp, fn)) for dp, _, fs in os.walk(fp) for fn in fs)
        print(f"  [DIR ] {name:35s} {cnt:5d} files  {tot/1e6:8.2f} MB")
    else:
        print(f"  [FILE] {name:35s} {os.path.getsize(fp)/1e6:8.2f} MB")

# Find EVERY file in FIN that is NEW or DIFFERENT compared to RAW!
print("\n=== FILES IN FINILIZED THAT DIFFER FROM RAW (excluding CARS/ and reshade-shaders/ textures) ===")
fin_modded = []
for k, (rel, fp, sz) in sorted(fin_f.items()):
    # skip huge reshade-shaders individual fx listings for summary, summarize them separately
    if k.startswith('reshade-shaders\\'):
        continue
    if k not in raw_f:
        fin_modded.append(('NEW_IN_FIN', rel, sz, k in dodi_f))
    else:
        _, rfp, rsz = raw_f[k]
        if sz != rsz:
            fin_modded.append(('SIZE_DIFF ', rel, sz, k in dodi_f))
        else:
            # for files <= 50MB or key folders, check hash
            if sz <= 50*1024*1024 or any(k.startswith(p) for p in ('global\\', 'tracks\\', 'frontend\\', 'scripts\\', 'mods\\')):
                if md5_file(fp) != md5_file(rfp):
                    fin_modded.append(('HASH_DIFF ', rel, sz, k in dodi_f))

# Group by top folder
by_top = {}
for tag, rel, sz, in_dodi in fin_modded:
    top = rel.split('\\')[0] if '\\' in rel else '(ROOT)'
    by_top.setdefault(top, []).append((tag, rel, sz, in_dodi))

for top, items in sorted(by_top.items()):
    print(f"\n--- {top} ({len(items)} modded/new files in FIN) ---")
    if top.upper() == 'CARS' and len(items) > 30:
        cars = sorted(set(rel.split('\\')[1] for _, rel, _, _ in items if len(rel.split('\\')) > 1))
        print(f"  Modified/new car folders ({len(cars)}): {', '.join(cars)}")
        continue
    for tag, rel, sz, in_dodi in items:
        dodi_status = "MISSING_IN_DODI"
        if in_dodi:
            _, dfp, dsz = dodi_f[rel.lower()]
            if dsz != sz:
                dodi_status = f"DIFF_SIZE(dodi={dsz:,})"
            elif sz <= 60*1024*1024:
                dodi_status = "IDENTICAL" if md5_file(os.path.join(FIN, rel)) == md5_file(dfp) else "DIFF_CONTENT"
            else:
                dodi_status = "SAME_SIZE(>60MB)"
        print(f"  [{tag}] {rel:58s} {sz:12,d} B  | {dodi_status}")

# Compare reshade-shaders folder between FIN and DODI
fin_rs = {k: v for k, v in fin_f.items() if k.startswith('reshade-shaders\\')}
dodi_rs = {k: v for k, v in dodi_f.items() if k.startswith('reshade-shaders\\')}
miss_rs = sorted(set(fin_rs) - set(dodi_rs))
diff_rs = []
for k in sorted(set(fin_rs) & set(dodi_rs)):
    if fin_rs[k][2] != dodi_rs[k][2] or md5_file(fin_rs[k][1]) != md5_file(dodi_rs[k][1]):
        diff_rs.append(k)
print(f"\n=== RESHADE-SHADERS DIFF: FIN={len(fin_rs)}, DODI={len(dodi_rs)}, MISSING_FROM_DODI={len(miss_rs)}, DIFF_CONTENT={len(diff_rs)} ===")
for k in miss_rs[:30]: print("  MISS:", k)
for k in diff_rs[:30]: print("  DIFF:", k)
