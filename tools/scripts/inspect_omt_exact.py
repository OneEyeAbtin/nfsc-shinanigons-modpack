import zipfile, marshal

lzip = r'<PROJECT_ROOT>\Shinanigons\_tools\OMT\OMT\OMT 0.5b\lib\library.zip'
with zipfile.ZipFile(lzip) as z:
    code = marshal.loads(z.read('omt__main__.pyc')[16:])

for c in code.co_consts:
    if hasattr(c, 'co_code') and c.co_name in ('OpenInstaller', 'AddGeomToInGame', 'RenameStream'):
        print(f'=== {c.co_name} ===')
        print('  vars:', c.co_varnames)
        print('  names:', c.co_names)
        print('  consts:', [x for x in c.co_consts if not hasattr(x, 'co_code')])
        print('  co_code hex len:', len(c.co_code))
