import os, sys, shutil, subprocess

BIN_RUNNER = r'<SCRATCH_DIR>\BinaryAutoRunner\bin\Release\net9.0-windows\BinaryAutoRunner.exe'
RUN_NFSMS = r'<SCRATCH_DIR>\run_nfsms.py'
UNP = r'<PROJECT_ROOT>\Shinanigons\_unpacked_new'

DODI = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi'
CYBER = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk'

# Check what languages actually exist in Dodi\LANGUAGES
langs = set(f.upper() for f in os.listdir(os.path.join(DODI, 'LANGUAGES')))
print('Available LANGUAGES:', sorted(langs))

# Patch ShelbyGT500 launch .end and Setup\install.end to only include present language files
sh_launch = os.path.join(UNP, r'ShelbyGT500_2020\ADDON\Binary Method\install_Ford_Mustang_Shelby_GT500.end')
sh_setup = os.path.join(UNP, r'ShelbyGT500_2020\ADDON\Binary Method\Setup\install.end')

new_launch_lines = []
for line in open(sh_launch, 'r', encoding='utf-8').read().splitlines():
    if 'LANGUAGES\\' in line.upper() and '_FRONTEND.BIN' in line.upper():
        fn = line.split('LANGUAGES\\')[-1].split('"')[0].upper()
        if fn not in langs:
            continue
    new_launch_lines.append(line)
open(sh_launch, 'w', encoding='utf-8').write('\n'.join(new_launch_lines) + '\n')

new_setup_lines = []
for line in open(sh_setup, 'r', encoding='utf-8').read().splitlines():
    if 'LANGUAGES\\' in line.upper() and '_FRONTEND.BIN' in line.upper():
        fn = line.split('LANGUAGES\\')[-1].split()[0].upper()
        if fn not in langs:
            continue
    new_setup_lines.append(line)
open(sh_setup, 'w', encoding='utf-8').write('\n'.join(new_setup_lines) + '\n')
print('[PATCHED] ShelbyGT500 language files filtered to installed languages.')

def run_bin(end_rel, target, choices):
    end_path = os.path.join(UNP, end_rel)
    cmd = [BIN_RUNNER, end_path, target] + choices
    print(f'\n>>> BIN [{os.path.basename(target)}]: {end_rel}')
    r = subprocess.run(cmd, capture_output=True, text=True)
    for line in (r.stdout + '\n' + r.stderr).splitlines():
        if any(k in line for k in ['FATAL', 'ERROR', 'SUCCESS', 'Saved', 'Errors', 'LOAD:', 'ERR']):
            print('  ', line)
    if r.returncode != 0:
        print('FULL STDOUT:\n', r.stdout[-2000:])
        print('FULL STDERR:\n', r.stderr[-2000:])
        raise RuntimeError(f'BinaryAutoRunner failed rc={r.returncode} on {end_rel}')

def run_vlt(nfsms_path, target):
    cmd = [sys.executable, RUN_NFSMS, nfsms_path, target, '--allow-errors']
    print(f'\n>>> VLT [{os.path.basename(target)}]: {os.path.basename(nfsms_path)}')
    r = subprocess.run(cmd, capture_output=True, text=True)
    for line in (r.stdout + '\n' + r.stderr).splitlines():
        if any(k in line for k in ['Executed:', 'ERR:', 'SUCCESS', 'Aborting', 'WARN', 'Copied', 'Promoted']):
            print('  ', line)
    if r.returncode != 0:
        print('FULL OUT:\n', r.stdout[-1500:], r.stderr[-1500:])
        raise RuntimeError(f'run_nfsms failed rc={r.returncode}')

BMW_CHOICES = [
    'Select your cars',
    'Install BMW 128i', 'Red',
    'Install BMW 335i (E92)', 'Dark Sky Blue',
    'Install BMW 850CSI', 'Black',
    'No install',  # BMWM3 exists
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
    'No install',  # BMWM3CSL exists
    'Install BMW M6 (F13)', 'Black',
    'Install BMW M3 GTS', 'Orange',
    'Install BMW M5 (E34)', 'Red',
    'Install BMW M3 (E30)', 'White',
    'No install',  # BMWM6 exists
]

master_vlt = r'<SCRATCH_DIR>\new_28_cars_master.nfsms'

def copy_r32_ec(target):
    ec_src = os.path.join(UNP, r'SKYLINER32\SKYLINER32\MAIN FILES\scripts\ExtendedCustomizationCars')
    ec_dst = os.path.join(target, r'scripts\ExtendedCustomizationCars')
    os.makedirs(ec_dst, exist_ok=True)
    for fn in os.listdir(ec_src):
        shutil.copy2(os.path.join(ec_src, fn), os.path.join(ec_dst, fn))

# --- Finish Dodi (BMW, M3GTR12, Acura Binary ALREADY done!) ---
print('\n==================== FINISHING DODI ====================')
run_bin(r'ShelbyGT500_2020\ADDON\Binary Method\install_Ford_Mustang_Shelby_GT500.end', DODI, [])
run_bin(r'MX5Miata\MX5 Miata\install.end', DODI, ['Install Mazda MX-5 Miata', 'Red'])
run_bin(r'SKYLINER32\SKYLINER32\MAIN FILES\R32 BINARY\INSTALL MEEE.end', DODI, [])
copy_r32_ec(DODI)
run_vlt(master_vlt, DODI)

# --- Full install on Cyberpunk ---
print('\n==================== FULL INSTALL CYBERPUNK ====================')
run_bin(r'BMW\install.end', CYBER, BMW_CHOICES)
run_bin(r'BMWM3GTRMW12Addon1.2\BMWM3GTR MW12 Addon 1.2\BMW M3 GTR 2012 [Add-on] Installer.end', CYBER, ['Install BMW M3 GTR 2012 [Add-on]'])
run_bin(r'Acura\Acura\install.end', CYBER, ['Install Acura Pack', 'Red', 'Blue', 'Blue', 'Grey', 'Dark Green'])
run_bin(r'ShelbyGT500_2020\ADDON\Binary Method\install_Ford_Mustang_Shelby_GT500.end', CYBER, [])
run_bin(r'MX5Miata\MX5 Miata\install.end', CYBER, ['Install Mazda MX-5 Miata', 'Red'])
run_bin(r'SKYLINER32\SKYLINER32\MAIN FILES\R32 BINARY\INSTALL MEEE.end', CYBER, [])
copy_r32_ec(CYBER)
run_vlt(master_vlt, CYBER)

print('\nDONE! ALL 28 NEW ADD-ON CARS INSTALLED IN BOTH BUILDS!')
