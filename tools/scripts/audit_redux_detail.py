import os, subprocess

LIST = r"<SCRATCH_DIR>\redux_filelist.txt"
RAR  = r"<DOWNLOADS_DIR>\NFS Carbon Redux 2.1.3 - Main - Modded Files.rar"
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"
CYB  = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk"
SZ7  = r"C:\Program Files (x86)\7-Zip\7z.exe"

raw_b = open(LIST, "rb").read()
txt = raw_b.decode("utf-16") if raw_b[:2] in (b"\xff\xfe", b"\xfe\xff") else raw_b.decode("utf-8", errors="ignore")
entries = []
cur = {}
for line in txt.splitlines():
    line = line.rstrip("\r\n")
    if not line:
        if "Path" in cur: entries.append(cur)
        cur = {}
    elif " = " in line:
        k, v = line.split(" = ", 1)
        cur[k.strip()] = v.strip()
if "Path" in cur: entries.append(cur)

PREFIX = "Need for Speed Carbon REDUX 2.1.3 - Main - ModdedFiles\\"
rel_files = []
for e in entries:
    if e.get("Folder") == "+": continue
    p = e["Path"]
    if p.startswith(PREFIX):
        rel_files.append((p[len(PREFIX):], int(e.get("Size", 0) or 0)))

by_top = {}
for rel, sz in rel_files:
    top = rel.split("\\")[0] if "\\" in rel else "(ROOT)"
    by_top.setdefault(top, []).append((rel, sz))

print("=== REDUX 2.1.3 SUBFOLDER BREAKDOWN ===")
for d, items in sorted(by_top.items()):
    print(f"  {d:28s}: {len(items):4d} files  {sum(s for _,s in items)/1e6:8.2f} MB")

# Cars comparison
dodi_cars = {d.lower() for d in os.listdir(os.path.join(DODI, "CARS")) if os.path.isdir(os.path.join(DODI, "CARS", d))}
redux_cars = {}
for rel, sz in by_top.get("CARS", []):
    parts = rel.split("\\")
    if len(parts) >= 2:
        redux_cars.setdefault(parts[1], 0)
        redux_cars[parts[1]] += sz

new_cars = sorted(c for c in redux_cars if c.lower() not in dodi_cars)
shared_cars = sorted(c for c in redux_cars if c.lower() in dodi_cars)
print(f"\n=== CARS ({len(redux_cars)} folders total) ===")
print(f"  NEW CARS NOT IN YOUR BUILD ({len(new_cars)}): {', '.join(new_cars)}")
print(f"  SHARED/MODDED CAR FOLDERS ({len(shared_cars)}): {', '.join(shared_cars)}")

# Print EVERY non-CARS file grouped by folder!
for d in sorted(by_top):
    if d == "CARS": continue
    print(f"\n--- {d} ({len(by_top[d])} files) ---")
    for rel, sz in sorted(by_top[d]):
        print(f"  {rel:75s} {sz/1e6:7.2f} MB")

# Extract Read Me - ModdedFiles.txt to stdout
print("\n=== Read Me - ModdedFiles.txt ===")
r = subprocess.run([SZ7, "x", "-so", RAR, "Read Me - ModdedFiles.txt"], capture_output=True)
print(r.stdout.decode("utf-8", errors="replace"))
