import os, re, subprocess

LIST = r"<SCRATCH_DIR>\redux_filelist.txt"
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"
CYB  = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk"

# Parse 7z -slt output (auto-handle UTF-16 from PowerShell redirection)
raw_b = open(LIST, "rb").read()
txt = raw_b.decode("utf-16") if raw_b[:2] in (b"\xff\xfe", b"\xfe\xff") else raw_b.decode("utf-8", errors="ignore")
entries = []
cur = {}
for line in txt.splitlines():
    line = line.rstrip("\r\n")
    if not line:
        if "Path" in cur:
            entries.append(cur)
        cur = {}
    elif " = " in line:
        k, v = line.split(" = ", 1)
        cur[k.strip()] = v.strip()
if "Path" in cur:
    entries.append(cur)

files = [e for e in entries if e.get("Folder") != "+"]
print(f"Total files in Redux 2.1.3 RAR: {len(files)}")

# Detect common prefix folder
paths = [e["Path"] for e in files]
top_folders = {}
for p in paths:
    top = p.split("\\")[0]
    top_folders[top] = top_folders.get(top, 0) + 1
print("Top-level entries:", sorted(top_folders.items()))

# Strip single root prefix if all share one
prefix = ""
if len(top_folders) == 1:
    prefix = next(iter(top_folders)) + "\\"
    rel_files = [(p[len(prefix):], int(e.get("Size", 0) or 0)) for p, e in zip(paths, files)]
else:
    rel_files = [(p, int(e.get("Size", 0) or 0)) for p, e in zip(paths, files)]

# Group by top folder after prefix
by_dir = {}
for rel, sz in rel_files:
    d = rel.split("\\")[0] if "\\" in rel else "(ROOT)"
    by_dir.setdefault(d, []).append((rel, sz))

print("\n=== REDUX 2.1.3 STRUCTURE ===")
for d, items in sorted(by_dir.items()):
    tot = sum(sz for _, sz in items)
    print(f"  {d:32s}: {len(items):5d} files  {tot/1e6:8.2f} MB")

# Compare scripts/*.asi against Dodi & Cyberpunk!
dodi_asi = {f.lower() for f in os.listdir(os.path.join(DODI, "scripts")) if f.lower().endswith(".asi")}
cyb_asi  = {f.lower() for f in os.listdir(os.path.join(CYB,  "scripts")) if f.lower().endswith(".asi")}
our_asi  = dodi_asi | cyb_asi

redux_asis = sorted(rel for rel, _ in rel_files if rel.lower().endswith(".asi"))
print(f"\n=== ALL .ASI PLUGINS IN REDUX ({len(redux_asis)}) ===")
for rel in redux_asis:
    bn = os.path.basename(rel).lower()
    st = "BOTH" if (bn in dodi_asi and bn in cyb_asi) else ("DODI_ONLY" if bn in dodi_asi else ("CYB_ONLY" if bn in cyb_asi else "MISSING_IN_OURS"))
    print(f"  [{st:15s}] {rel}")

# Compare CARS/ folders against Dodi!
dodi_cars = {d.lower() for d in os.listdir(os.path.join(DODI, "CARS")) if os.path.isdir(os.path.join(DODI, "CARS", d))}
redux_cars = {}
for rel, sz in rel_files:
    parts = rel.split("\\")
    if len(parts) >= 2 and parts[0].upper() == "CARS":
        redux_cars.setdefault(parts[1], []).append(parts[-1])

new_cars = sorted(c for c in redux_cars if c.lower() not in dodi_cars)
shared_cars = sorted(c for c in redux_cars if c.lower() in dodi_cars)
print(f"\n=== CARS IN REDUX: {len(redux_cars)} folders (NEW vs ours: {len(new_cars)}, SHARED/VANILLA-REPLACED: {len(shared_cars)}) ===")
print("  NEW CARS (you don't have):", ", ".join(new_cars))
print("  SHARED/MODDED CAR FOLDERS:", ", ".join(shared_cars))

# Check UnlimiterData / scripts subfolders / CustomHUD / Binary / etc.
print("\n=== SCRIPTS SUBFOLDERS & KEY FILES IN REDUX ===")
scr_items = sorted(rel for rel, _ in rel_files if rel.lower().startswith("scripts\\"))
scr_dirs = sorted(set("\\".join(r.split("\\")[:2]) for r in scr_items if r.count("\\") >= 2))
print("  scripts\\ subfolders:", scr_dirs)
for rel, sz in sorted(rel_files):
    low = rel.lower()
    if low.endswith((".txt", ".md", ".pdf", ".nfo", ".bat", ".exe")) or low.startswith(("mods\\", "tracks\\", "global\\", "frontend\\", "sound\\", "shaders\\", "fx\\")):
        if not low.startswith("reshade-shaders\\"):
            print(f"  {rel:68s} {sz/1e6:7.2f} MB")
