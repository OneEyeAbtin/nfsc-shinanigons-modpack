import os, sys, shutil, subprocess

BIN_RUNNER = r'<SCRATCH_DIR>\BinaryAutoRunner\bin\Release\net9.0-windows\BinaryAutoRunner.exe'
RUN_NFSMS = r'<SCRATCH_DIR>\run_nfsms.py'
UNP = r'<PROJECT_ROOT>\Shinanigons\_unpacked_new'

TARGETS = [
    r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi',
    r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk',
]

# --- Patch upstream modder typos inside _unpacked_new (NOT original archives!) ---
# 1. BMW bmwm5f10.end: first copy_collection had DBModelParts instead of CarTypeInfos
m5f10_end = os.path.join(UNP, r'BMW\_files\Setups\bmwm5f10.end')
txt = open(m5f10_end, 'r', encoding='utf-8', errors='replace').read()
bad_line = 'copy_collection GLOBAL\\GLOBALB.LZC DBModelParts JAGUARXK BMWM5F10\nupdate_collection GLOBAL\\GLOBALB.LZC CarTypeInfos BMWM5F10 ManufacturerName BMW'
good_line = 'copy_collection GLOBAL\\GLOBALB.LZC CarTypeInfos JAGUARXK BMWM5F10\nupdate_collection GLOBAL\\GLOBALB.LZC CarTypeInfos BMWM5F10 ManufacturerName BMW'
if bad_line.replace('\n', '\r\n') in txt:
    txt = txt.replace(bad_line.replace('\n', '\r\n'), good_line.replace('\n', '\r\n'), 1)
    open(m5f10_end, 'w', encoding='utf-8').write(txt)
    print('[PATCHED] BMW bmwm5f10.end CarTypeInfos typo (CRLF)')
elif bad_line in txt:
    txt = txt.replace(bad_line, good_line, 1)
    open(m5f10_end, 'w', encoding='utf-8').write(txt)
    print('[PATCHED] BMW bmwm5f10.end CarTypeInfos typo (LF)')

# 2. ShelbyGT500 install.end: fix MUSTANGGT -> SHELBY500 & DEFAULT -> FRONTENDTEXTURES
sh_end = os.path.join(UNP, r'ShelbyGT500_2020\ADDON\Binary Method\Setup\install.end')
stxt = open(sh_end, 'r', encoding='utf-8', errors='replace').read()
changed = False
if 'TPKBlocks DEFAULT SECONDARY_LOGO_SHELBY500' in stxt:
    stxt = stxt.replace('TPKBlocks DEFAULT SECONDARY_LOGO_SHELBY500', 'TPKBlocks FRONTENDTEXTURES SECONDARY_LOGO_SHELBY500')
    changed = True
if 'CarTypeInfos MUSTANGGT ManufacturerName SHELBY' in stxt:
    stxt = stxt.replace('CarTypeInfos MUSTANGGT ManufacturerName SHELBY', 'CarTypeInfos SHELBY500 ManufacturerName SHELBY')
    changed = True
if changed:
    open(sh_end, 'w', encoding='utf-8').write(stxt)
    print('[PATCHED] ShelbyGT500 install.end FRONTENDTEXTURES & SHELBY500 manufacturer')

def run_bin(end_rel, target, choices):
    end_path = os.path.join(UNP, end_rel)
    cmd = [BIN_RUNNER, end_path, target] + choices
    print(f'\n>>> BIN [{os.path.basename(target)}]: {end_rel}')
    r = subprocess.run(cmd, capture_output=True, text=True)
    for line in (r.stdout + '\n' + r.stderr).splitlines():
        if any(k in line for k in ['FATAL', 'ERROR', 'SUCCESS', 'Saved', 'PROMPT', 'Selected', 'Errors']):
            print('  ', line)
    if r.returncode != 0:
        print('FULL STDOUT:\n', r.stdout[-2000:])
        print('FULL STDERR:\n', r.stderr[-2000:])
        raise RuntimeError(f'BinaryAutoRunner failed rc={r.returncode} on {end_rel}')

def run_vlt(nfsms_rel, target, extra=None):
    p = os.path.join(UNP, nfsms_rel)
    cmd = [sys.executable, RUN_NFSMS, p, target, '--allow-errors'] + (extra or [])
    print(f'>>> VLT [{os.path.basename(target)}]: {nfsms_rel}')
    r = subprocess.run(cmd, capture_output=True, text=True)
    for line in (r.stdout + '\n' + r.stderr).splitlines():
        if any(k in line for k in ['Executed:', 'ERR:', 'SUCCESS', 'Aborting', 'WARN', 'Copied']):
            print('  ', line)
    if r.returncode != 0:
        print('FULL OUT:\n', r.stdout[-1500:], r.stderr[-1500:])
        raise RuntimeError(f'run_nfsms failed rc={r.returncode} on {nfsms_rel}')

# BMW select_car.end order of 22 comboboxes (skipping BMWM3, BMWM3CSL, BMWM6!)
BMW_CHOICES = [
    'Select your cars',
    'Install BMW 128i', 'Red',
    'Install BMW 335i (E92)', 'Dark Sky Blue',
    'Install BMW 850CSI', 'Black',
    'No install',  # BMW M3 E46 (BMWM3 exists)
    'Install BMW M3 (E92)', 'Red',
    'Install BMW M5', 'White',
    'Install BMW M5 (E60)', 'Silver',
    'Install BMW M635CSI', 'Dark Red',
    'Install BMW X6 M', 'Grey',
    'Install BMW Z4 sDrive30i', 'Dark Blue',
    'Install BMW 135i', 'Dark Blue',
    'Install BMW M5 (F10)', 'Silver',
    'Install BMW M3 (E36)', 'Yellow',
    'Install BMW 2002 Turbo', 'White',
    'Install BMW X5 xDrive48i', 'Black',
    'Install BMW Z8', 'Light Silver',
    'No install',  # BMW M3 CSL (BMWM3CSL exists)
    'Install BMW M6 (F13)', 'Black',
    'Install BMW M3 GTS', 'Orange',
    'Install BMW M5 (E34)', 'Red',
    'Install BMW M3 (E30)', 'White',
    'No install',  # BMW M6 (BMWM6 exists)
]

BMW_19 = [
    '128I', '335E92', '850CSI', 'BMWM3E92', 'BMWM5', 'BMWM5E60', 'M635CSI',
    'X6M', 'Z4', '135I', 'BMWM5F10', 'BMWM3E36', '2002TURBO', 'X5', 'Z8',
    'BMWM6F13', 'BMWM3GTS', 'BMWM5E34', 'BMWM3E30'
]
ACURA_5 = ['INTEGRATYPER', 'NSX', 'NSX17', 'RLASPEC', 'TSX']

# Build combined VLT master scripts in scratch so OGVI only loads/saves ONCE per build (super fast!)
def build_combined_vlt(out_path):
    lines = []
    # 1. BMWM3GTRMW12
    lines.append(f'script "{os.path.join(UNP, r"BMWM3GTRMW12Addon1.2\BMWM3GTR MW12 Addon 1.2\_setup\vlt_install.nfsms")}"')
    # 2. Acura 5
    for c in ACURA_5:
        lines.append(f'script "{os.path.join(UNP, rf"Acura\Acura\_files\Setups\{c}.nfsms")}"')
        lines.append(f'script "{os.path.join(UNP, rf"Acura\Acura\_files\Setups\{c}\{c}.nfsms")}"')
    # 3. ShelbyGT500_2020
    lines.append(f'script "{os.path.join(UNP, r"ShelbyGT500_2020\ADDON\Install.nfsms")}"')
    # 4. MX5Miata
    lines.append(f'script "{os.path.join(UNP, r"MX5Miata\MX5 Miata\_files\Setups\MX5MIATA.nfsms")}"')
    lines.append(f'script "{os.path.join(UNP, r"MX5Miata\MX5 Miata\_files\Setups\MX5MIATA\MX5MIATA.nfsms")}"')
    # 5. SKYLINER32
    lines.append(f'script "{os.path.join(UNP, r"SKYLINER32\SKYLINER32\MAIN FILES\R32nfsms.nfsms")}"')
    # 6. BMW 19
    for c in BMW_19:
        lines.append(f'script "{os.path.join(UNP, rf"BMW\_files\Setups\{c}.nfsms")}"')
        lines.append(f'script "{os.path.join(UNP, rf"BMW\_files\Setups\{c}\{c}.nfsms")}"')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')

master_vlt = r'<SCRATCH_DIR>\new_28_cars_master.nfsms'
build_combined_vlt(master_vlt)

for target in TARGETS:
    print(f'\n==================== TARGET: {target} ====================')
    # Binary installs
    run_bin(r'BMW\install.end', target, BMW_CHOICES)
    run_bin(r'BMWM3GTRMW12Addon1.2\BMWM3GTR MW12 Addon 1.2\BMW M3 GTR 2012 [Add-on] Installer.end', target, ['Install BMW M3 GTR 2012 [Add-on]'])
    run_bin(r'Acura\Acura\install.end', target, ['Install Acura Pack', 'Red', 'Blue', 'Blue', 'Grey', 'Dark Green'])
    run_bin(r'ShelbyGT500_2020\ADDON\Binary Method\install_Ford_Mustang_Shelby_GT500.end', target, [])
    run_bin(r'MX5Miata\MX5 Miata\install.end', target, ['Install Mazda MX-5 Miata', 'Red'])
    run_bin(r'SKYLINER32\SKYLINER32\MAIN FILES\R32 BINARY\INSTALL MEEE.end', target, [])

    # Copy SKYLINER32 ExtendedCustomizationCars file
    ec_src = os.path.join(UNP, r'SKYLINER32\SKYLINER32\MAIN FILES\scripts\ExtendedCustomizationCars')
    ec_dst = os.path.join(target, r'scripts\ExtendedCustomizationCars')
    os.makedirs(ec_dst, exist_ok=True)
    for fn in os.listdir(ec_src):
        shutil.copy2(os.path.join(ec_src, fn), os.path.join(ec_dst, fn))
        print(f'  Copied EC config: {fn}')

    # Single combined VLT run (also copies all GEOMETRY.BIN, TEXTURES.BIN, and Shelby .gin audio!)
    run_vlt(master_vlt, target)

print('\nALL 28 NEW ADD-ON CARS INSTALLED INTO BOTH BUILDS!')
