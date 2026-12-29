import os, ctypes, struct, re

# 1. Check SysWOW64 XInput & DirectX DLLs (32-bit!)
syswow = r'C:\Windows\SysWOW64'
print('=== 32-bit XInput / D3DX9 DLLs in SysWOW64 ===')
for dll in ['xinput1_3.dll', 'xinput1_4.dll', 'xinput9_1_0.dll', 'd3dx9_30.dll', 'd3dx9_43.dll', 'dinput8.dll']:
    p = os.path.join(syswow, dll)
    print(f'  {dll}: {"EXISTS (" + str(os.path.getsize(p)) + " B)" if os.path.exists(p) else "MISSING!"}')

# 2. Check DLL imports of NFS_XtendedInput.asi
xi_asi = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk\scripts\NFS_XtendedInput.asi'
data = open(xi_asi, 'rb').read()
dll_refs = sorted(set(s.decode() for s in re.findall(rb'[A-Za-z0-9_.-]+\.dll', data, re.I)))
print('\n=== NFS_XtendedInput.asi DLL references ===')
print(' ', dll_refs)

# 3. Query XInput ports 0..3 live!
print('\n=== LIVE XINPUT PORTS (0..3) ===')
for xdll in ['xinput1_4.dll', 'xinput1_3.dll', 'xinput9_1_0.dll']:
    try:
        lib = ctypes.windll.LoadLibrary(xdll)
        buf = ctypes.create_string_buffer(16)
        states = []
        for i in range(4):
            res = lib.XInputGetState(i, buf)
            states.append(f'Port{i}={"CONNECTED" if res==0 else f"err({res})"}')
        print(f'  {xdll}: ' + ', '.join(states))
        break
    except Exception as e:
        print(f'  {xdll}: load failed ({e})')

# 4. Check Cyberpunk vs Dodi shaders and save/ folders
for b in ['Shinanigons - Cyberpunk', 'Shinanigons - Dodi']:
    bp = rf'<PROJECT_ROOT>\Shinanigons\{b}'
    sh = os.path.join(bp, 'shaders')
    sv = os.path.join(bp, 'save')
    print(f'\n=== {b} ===')
    print('  shaders:', sorted(os.listdir(sh)) if os.path.exists(sh) else 'NONE')
    print('  save:', sorted(os.listdir(sv)) if os.path.exists(sv) else 'NONE')
    xm = os.path.join(bp, 'scripts', 'XtendedInputMaps')
    print('  XtendedInputMaps:', sorted(os.listdir(xm)) if os.path.exists(xm) else 'NONE (XtendedInput has not created a profile map yet!)')
