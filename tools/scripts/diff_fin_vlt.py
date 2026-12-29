import os, subprocess, shutil, hashlib

CLI = r"<OGVI_DIR>\Attribulator.CLI.exe"
FIN_G = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered\GLOBAL"
RAW_G = r"<PROJECT_ROOT>\raw\Need for Speed Carbon\GLOBAL"
DODI_G = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\GLOBAL"

# List available profiles/formats
r = subprocess.run([CLI, "list-profiles"], capture_output=True, text=True)
print("list-profiles:", r.stdout, r.stderr)
r2 = subprocess.run([CLI, "--help"], capture_output=True, text=True)
print("help:", r2.stdout[:600])

scratch = r"<SCRATCH_DIR>\vlt_fin_audit"
if os.path.exists(scratch):
    shutil.rmtree(scratch)
os.makedirs(scratch)

def unpack_vlt(src_global, tag):
    out = os.path.join(scratch, tag)
    cmd = [CLI, "unpack", "-i", src_global, "-o", out, "-p", "CARBON_PC", "-f", "YML"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        # try lowercase carbon
        cmd = [CLI, "unpack", "-i", src_global, "-o", out, "-p", "CARBON_PC", "-f", "yaml"]
        r = subprocess.run(cmd, capture_output=True, text=True)
    print(f"Unpack {tag}: rc={r.returncode} out={r.stdout.strip()[:120]} err={r.stderr.strip()[:200]}")
    return out

out_raw = unpack_vlt(RAW_G, "raw")
out_fin = unpack_vlt(FIN_G, "fin")

def walk_yml(root):
    res = {}
    if not os.path.exists(root): return res
    for dp, _, fns in os.walk(root):
        for fn in fns:
            fp = os.path.join(dp, fn)
            rel = os.path.relpath(fp, root)
            res[rel.lower()] = (rel, fp)
    return res

raw_y = walk_yml(out_raw)
fin_y = walk_yml(out_fin)
added = sorted(set(fin_y) - set(raw_y))
removed = sorted(set(raw_y) - set(fin_y))
changed = []
for k in sorted(set(fin_y) & set(raw_y)):
    if open(raw_y[k][1], 'rb').read() != open(fin_y[k][1], 'rb').read():
        changed.append(fin_y[k][0])

print(f"\n=== FIN VLT vs RAW VLT: added={len(added)}, removed={len(removed)}, changed={len(changed)} ===")
by_cls = {}
for rel in changed:
    cls = rel.split('\\')[0] if '\\' in rel else rel
    by_cls.setdefault(cls, []).append(rel)
for cls, items in sorted(by_cls.items()):
    print(f"  CHANGED [{cls:28s}]: {len(items):3d} -> {', '.join(os.path.basename(x) for x in items[:8])}" + (" ..." if len(items)>8 else ""))

by_cls_a = {}
for k in added:
    rel = fin_y[k][0]
    cls = rel.split('\\')[0] if '\\' in rel else rel
    by_cls_a.setdefault(cls, []).append(rel)
for cls, items in sorted(by_cls_a.items()):
    print(f"  ADDED   [{cls:28s}]: {len(items):3d} -> {', '.join(os.path.basename(x) for x in items[:8])}" + (" ..." if len(items)>8 else ""))
