import os, sys, subprocess

BIN_RUNNER = r'<SCRATCH_DIR>\BinaryAutoRunner\bin\Release\net9.0-windows\BinaryAutoRunner.exe'
RUN_NFSMS  = r'<SCRATCH_DIR>\run_nfsms.py'
IMP_COMPAT = r'<PROJECT_ROOT>\Shinanigons\_unpacked\improvement mod v2\ModCompatibility'

# Build VLT script to set RandomOpponent = False on all 56 add-on cars so AI never spawns with missing bodykits!
addons = [
    'agera', 'terzo', 'rx7rz',
    '2000gtr', '200sx', '911rsr', 'bmwm3csl', 'bmwm6', 'conss10', 'gtimk1', 'r8lms', 'vantage', 'veyron',
    's2u164', 'rr3787', 'tdf288', 'rr3countach', 'j2r33', 's2urtr', 's1fxx', 'rr3f1gtr', 'cmwdiablo', 'hp2010ccxr', 's2ureventon', 'pc15procar', 'j2judge', 'heatf40',
    'm3gtr12', 'integratyper', 'nsx', 'nsx17', 'rlaspec', 'tsx', 'shelby500', 'mx5miata', 'skyliner32', 'regera',
    '128i', '335e92', '850csi', 'bmwm3e92', 'bmwm5', 'bmwm5e60', 'm635csi', 'x6m', 'z4', '135i', 'bmwm5f10', 'bmwm3e36', '2002turbo', 'x5', 'z8', 'bmwm6f13', 'bmwm3gts', 'bmwm5e34', 'bmwm3e30'
]
vlt_lines = ['# Disable AI RandomOpponent on add-on cars (prevents invisible/missing bodykits on AI racers)']
for c in addons:
    vlt_lines.append(f'add_field pvehicle {c} RandomOpponent')
    vlt_lines.append(f'update_field pvehicle {c} RandomOpponent False')
vlt_path = r'<SCRATCH_DIR>\fix_ai_addons.nfsms'
open(vlt_path, 'w', encoding='utf-8').write('\n'.join(vlt_lines) + '\n')

def is_writable(target):
    for rel in [r'GLOBAL\GLOBALB.LZC', r'GLOBAL\attributes.bin', r'GLOBAL\FE_ATTRIB.bin', r'FRONTEND\FRONTB1.LZC', r'FRONTEND\FRONTB2.BUN']:
        p = os.path.join(target, rel)
        try:
            with open(p, 'r+b'): pass
        except OSError as e:
            print(f'[LOCKED] {p}: {e}')
            return False
    return True

def run_bin(end_path, target, choices):
    r = subprocess.run([BIN_RUNNER, end_path, target] + choices, capture_output=True, text=True)
    for line in (r.stdout + '\n' + r.stderr).splitlines():
        if any(k in line for k in ['Errors:', 'ERR ', 'FATAL', 'SUCCESS', 'Selected']):
            print('  BIN:', line)
    if r.returncode != 0:
        print(r.stdout[-1500:], r.stderr[-1500:])
        raise RuntimeError(f'Binary failed on {end_path}')

for target in [
    r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk',
    r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi',
]:
    name = os.path.basename(target)
    print(f'\n================ {name} ================')
    if not is_writable(target):
        print(f'[SKIPPED {name}] Files locked by running NFSC.exe -- close the game first!')
        continue

    # 1. Fix AI missing car bodies (VLT RandomOpponent=False on 56 add-on cars)
    r = subprocess.run([sys.executable, RUN_NFSMS, vlt_path, target, '--allow-errors'], capture_output=True, text=True)
    for line in (r.stdout + '\n' + r.stderr).splitlines():
        if any(k in line for k in ['Executed:', 'SUCCESS', 'Promoted']):
            print('  VLT:', line)

    # 2. Apply official Improvement Mod V2 ModCompatibility patches (fixes WorldMapMain event menu + EC wheels + StylePoint vinyl FNG!)
    print('  -> ModCompatibility: ExtendedCustomization')
    run_bin(os.path.join(IMP_COMPAT, r'ExtendedCustomization\Install.end'), target, [])
    print('  -> ModCompatibility: RemasteredUI (WorldMapMain + FrontB2 FNGs)')
    run_bin(os.path.join(IMP_COMPAT, r'RemasteredUI\Install.end'), target, ['Vanilla Carbon (Unmodded)'])
    print('  -> ModCompatibility: StylePoint')
    run_bin(os.path.join(IMP_COMPAT, r'StylePoint\Install.end'), target, [])
