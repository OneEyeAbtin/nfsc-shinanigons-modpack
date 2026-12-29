import zipfile, marshal, dis, os

lzip = r'<PROJECT_ROOT>\Shinanigons\_tools\OMT\OMT\OMT 0.5b\lib\library.zip'
with zipfile.ZipFile(lzip) as z:
    code = marshal.loads(z.read('omt__main__.pyc')[16:])

for c in code.co_consts:
    if hasattr(c, 'co_code') and c.co_name in ('OpenInstaller', 'AddGeometry', 'ReplaceHash', 'add_model_to_file', 'find_hash_and_replace', 'Pack', 'SMU'):
        print(f'\n=== FUNC {c.co_name} (vars={c.co_varnames}, consts={c.co_consts[:15]}) ===')
        for inst in dis.get_instructions(c):
            if inst.opname not in ('CACHE', 'RESUME'):
                print(f'  {inst.offset:4d} {inst.opname:22s} {inst.argrepr}')

# Also list all function names in omt__main__.pyc
print('\n=== ALL FUNCTIONS IN OMT ===')
print([c.co_name for c in code.co_consts if hasattr(c, 'co_code')])

# Also inspect Cyberdized Miscellaneous ends 1..5
u = r'<PROJECT_ROOT>\Shinanigons\_unpacked'
for i in range(1, 6):
    p = os.path.join(u, 'Cyberdized Projekt', 'Miscellaneous', 'scr', 'ends', f'{i}.end')
    print(f'\n=== Cyberdized Misc ends/{i}.end ===')
    print(open(p, 'r', errors='replace').read()[:700])
