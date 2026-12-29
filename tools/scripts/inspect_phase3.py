import os, zipfile, marshal, dis

# 1. Inspect OMT's omt__main__.pyc from library.zip using OMT's own python311? Wait - we have python 3.12, let's check magic/version!
lzip = r'<PROJECT_ROOT>\Shinanigons\_tools\OMT\OMT\OMT 0.5b\lib\library.zip'
with zipfile.ZipFile(lzip) as z:
    raw = z.read('omt__main__.pyc')
print(f'omt__main__.pyc size={len(raw)}, magic={raw[:4].hex()}')
# Extract strings/constants from pyc even across 3.11->3.12 if marshal differs
import re
print('--- omt__main__.pyc readable identifiers/strings ---')
# Try marshal.loads first (Python 3.11 pyc header is 16 bytes)
try:
    code = marshal.loads(raw[16:])
    print('Marshal loaded OK! Disassembling:')
    def dump_code(co, indent=0):
        print('  '*indent + f'CODE {co.co_name} args={co.co_varnames[:co.co_argcount]}')
        if co.co_name in ('add_model_to_file', 'find_hash_and_replace', 'import_mod', 'ImportMod', 'add_geometry', 'replace_hash') or 'mod' in co.co_name.lower() or 'omt' in co.co_name.lower() or 'hash' in co.co_name.lower() or 'geom' in co.co_name.lower() or 'file' in co.co_name.lower():
            for inst in dis.get_instructions(co):
                print('  '*(indent+1) + f'{inst.offset:4d} {inst.opname:22s} {inst.argrepr}')
        for c in co.co_consts:
            if hasattr(c, 'co_code'):
                dump_code(c, indent+1)
    dump_code(code)
except Exception as e:
    print('Marshal failed (3.11 vs 3.12):', e)
    # List all ASCII strings in raw pyc
    strs = [s.decode('ascii') for s in re.findall(rb'[ -~]{4,}', raw)]
    for s in strs[:120]:
        print(' ', s)

# 2. Inspect Cyberdized Projekt & 8K HDRI Skyboxes prompts
u = r'<PROJECT_ROOT>\Shinanigons\_unpacked'
for rel in [
    r'Cyberdized Projekt\Main Files\necessary\initiate.end',
    r'Cyberdized Projekt\Main Files\necessary\scripts\texwiz.end',
    r'Cyberdized Projekt\Miscellaneous\scr\misc.end',
    r'8K HDRI Skyboxes\NFSC-8KHDRI\assets\main.end',
]:
    p = os.path.join(u, rel)
    print(f'\n=== {rel} ===')
    print(open(p, 'r', errors='replace').read()[:2200])
