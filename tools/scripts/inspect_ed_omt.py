import os, re, zipfile

ed_exe = r'<PROJECT_ROOT>\Shinanigons\_tools\Ed\Ed.exe'
d = open(ed_exe, 'rb').read()
u16 = [s.decode('utf-16le') for s in re.findall(rb'(?:[\x20-\x7e]\x00){5,}', d)]
hits = [s for s in u16 if any(k in s.lower() for k in ('cartype', 'spoiler', 'collision', 'frontb', 'globalb', 'recompiler', 'xnfstpk', 'bchunk', 'english', 'copyfrom'))]
print('=== Ed.exe UTF-16 hits ===')
for h in hits[:45]:
    print(' ', h)

omt_dir = r'<PROJECT_ROOT>\Shinanigons\_tools\OMT\OMT\OMT 0.5b'
print('\n=== OMT dir contents ===')
for f in sorted(os.listdir(omt_dir)):
    fp = os.path.join(omt_dir, f)
    sz = os.path.getsize(fp) if os.path.isfile(fp) else 'DIR'
    print(f'  {f} ({sz})')
lzip = os.path.join(omt_dir, 'lib', 'library.zip')
with zipfile.ZipFile(lzip) as z:
    omt_entries = [n for n in z.namelist() if any(k in n.lower() for k in ('omt', 'main', 'mod', 'geom', 'stream', 'hash'))]
    print('  library.zip interesting:', omt_entries[:30])
    # Also check OMT__main__.pyc
    mains = [n for n in z.namelist() if '__main__' in n or 'OMT' in n]
    print('  library.zip mains:', mains)
