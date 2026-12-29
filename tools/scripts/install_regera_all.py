import os, sys, shutil, subprocess

BIN_RUNNER = r'<SCRATCH_DIR>\BinaryAutoRunner\bin\Release\net9.0-windows\BinaryAutoRunner.exe'
RUN_NFSMS = r'<SCRATCH_DIR>\run_nfsms.py'
REG_DIR = r'<SCRATCH_DIR>\regera_addon'

TARGETS = [
    r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi',
    r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk',
]

# 1. Write Binary launch + setup scripts for standalone REGERA
launch_end = r'''[VERSN1]
{
  "Usage": "User",
  "Game": "Carbon",
  "Directory": "",
  "Endscript": "setup_regera.end",
  "Files": [
    "GLOBAL\\GLOBALA.BUN",
    "GLOBAL\\GLOBALB.LZC",
    "FRONTEND\\FRONTB1.LZC",
    "LANGUAGES\\ENGLISH_FRONTEND.BIN",
    "LANGUAGES\\LABELS_FRONTEND.BIN"
  ],
  "Links": [
    { "LoadType": "Attributes", "PathType": "Absolute", "File": "GLOBAL\\attributes.bin" },
    { "LoadType": "FeAttrib", "PathType": "Absolute", "File": "GLOBAL\\FE_ATTRIB.bin" },
    { "LoadType": "Labels", "PathType": "Absolute", "File": "LANGUAGES\\Labels_Global.bin" },
    { "LoadType": "Labels", "PathType": "Absolute", "File": "LANGUAGES\\Labels.bin" }
  ]
}
'''
setup_end = r'''[VERSN2]
add_string LANGUAGES\ENGLISH_FRONTEND.BIN STRBlocks Frontend AUTO CARNAME_KOENIGSEGG_REGERA "Koenigsegg Regera"
add_string LANGUAGES\LABELS_FRONTEND.BIN STRBlocks Frontend AUTO CARNAME_KOENIGSEGG_REGERA CARNAME_KOENIGSEGG_REGERA
add_or_replace_texture FRONTEND\FRONTB1.LZC TPKBlocks FRONTENDTEXTURES SECONDARY_LOGO_REGERA SECONDARY_LOGO_REGERA "SECONDARY_LOGO_REGERA.dds"
copy_collection GLOBAL\GLOBALB.LZC CarTypeInfos R8 REGERA
update_collection GLOBAL\GLOBALB.LZC CarTypeInfos REGERA ManufacturerName KOENIGSEGG
copy_collection GLOBAL\GLOBALB.LZC Collisions R8 REGERA
copy_collection GLOBAL\GLOBALB.LZC DBModelParts R8 REGERA
'''
open(os.path.join(REG_DIR, 'install_regera.end'), 'w', encoding='utf-8').write(launch_end)
open(os.path.join(REG_DIR, 'setup_regera.end'), 'w', encoding='utf-8').write(setup_end)

# 2. Write VLT script for standalone REGERA + NSX fix + restore 17 truncated unlocks + add 28 new unlocks
vlt_lines = [
    '# Fix Acura NSX missing frontend class',
    'update_field pvehicle nsx frontend Class frontend',
    'update_field pvehicle nsx frontend Collection nsx',
    '',
    '# Standalone Koenigsegg Regera (REGERA) - does NOT touch Audi R8!',
    'copy_node frontend agera koenigsegg regera',
    'update_field frontend regera Cost 250000',
    'update_field frontend regera UnlockedAt 14',
    'update_field frontend regera IsCustomizable True',
    '',
    'copy_node ecar r8 racers regera',
    'update_field ecar regera StockPresetSkin 0',
    'update_field ecar regera TireOffsets[0] X 1.325',
    'update_field ecar regera TireOffsets[0] Y 0.935',
    'update_field ecar regera TireOffsets[0] Z 0',
    'update_field ecar regera TireOffsets[0] W 0.335',
    'update_field ecar regera TireOffsets[1] X 1.325',
    'update_field ecar regera TireOffsets[1] Y -0.935',
    'update_field ecar regera TireOffsets[1] Z 0',
    'update_field ecar regera TireOffsets[1] W 0.335',
    'update_field ecar regera TireOffsets[2] X -1.33',
    'update_field ecar regera TireOffsets[2] Y -0.955',
    'update_field ecar regera TireOffsets[2] Z 0',
    'update_field ecar regera TireOffsets[2] W 0.3425',
    'update_field ecar regera TireOffsets[3] X -1.33',
    'update_field ecar regera TireOffsets[3] Y 0.955',
    'update_field ecar regera TireOffsets[3] Z 0',
    'update_field ecar regera TireOffsets[3] W 0.3425',
    'update_field ecar regera RideHeight -0.8',
    'update_field ecar regera CamberFront 0.3',
    'update_field ecar regera CamberRear 0.2',
    'update_field ecar regera WheelWell 21.7',
    'update_field ecar regera FECompressions[0] 0.18',
    'update_field ecar regera FECompressions[1] 0.18',
    'update_field ecar regera ReflectionOffset -0.03',
    'update_field ecar regera WheelSpokeCount -7',
    '',
    'copy_node pvehicle agera exotic regera',
    'update_field pvehicle regera MODEL Value REGERA',
    'update_field pvehicle regera frontend Collection regera',
    'update_field pvehicle regera MASS 1590',
    'update_field pvehicle regera HandlingRating[0] 90',
    'update_field pvehicle regera HandlingRating[1] 91',
    'update_field pvehicle regera PlayerUsable True',
    'update_field pvehicle regera TunedByProduction True',
    '',
]

# Restore 17 unlocks truncated by SKYLINER32 + add 28 new cars (skyliner32 is already slot 69!)
restored_17 = [
    'agera', 'terzo', 'rx7rz',
    's2u164', 'rr3787', 'tdf288', 'rr3countach', 'j2r33', 's2urtr', 's1fxx',
    'rr3f1gtr', 'cmwdiablo', 'hp2010ccxr', 's2ureventon', 'pc15procar', 'j2judge', 'heatf40'
]
new_28 = [
    'm3gtr12', 'integratyper', 'nsx', 'nsx17', 'rlaspec', 'tsx',
    'shelby500', 'mx5miata',
    '128i', '335e92', '850csi', 'bmwm3e92', 'bmwm5', 'bmwm5e60', 'm635csi',
    'x6m', 'z4', '135i', 'bmwm5f10', 'bmwm3e36', '2002turbo', 'x5', 'z8',
    'bmwm6f13', 'bmwm3gts', 'bmwm5e34', 'bmwm3e30',
    'regera'
]

# Create unlock nodes for the 28 new cars (the restored_17 already have their nodes!)
for c in new_28:
    vlt_lines.append(f'copy_node gameplay rewards/car_unlocks/zonda vehicle_unlock rewards/car_unlocks/{c}')
    vlt_lines.append(f'update_field gameplay rewards/car_unlocks/{c} pvehicle {c}')

all_append = restored_17 + new_28
total_len = 70 + len(all_append)  # 70 + 45 = 115!
vlt_lines.append(f'resize_field gameplay rewards/car_unlocks Children {total_len}')
for idx, c in enumerate(all_append, start=70):
    vlt_lines.append(f'update_field gameplay rewards/car_unlocks Children[{idx}] rewards/car_unlocks/{c}')

vlt_path = os.path.join(REG_DIR, 'install_regera_and_unlocks.nfsms')
open(vlt_path, 'w', encoding='utf-8').write('\n'.join(vlt_lines) + '\n')

for target in TARGETS:
    print(f'\n==================== REGERA + UNLOCKS: {os.path.basename(target)} ====================')
    dst_car = os.path.join(target, 'CARS', 'REGERA')
    os.makedirs(dst_car, exist_ok=True)
    shutil.copy2(os.path.join(REG_DIR, 'CARS', 'REGERA', 'GEOMETRY.BIN'), os.path.join(dst_car, 'GEOMETRY.BIN'))
    shutil.copy2(os.path.join(REG_DIR, 'CARS', 'REGERA', 'TEXTURES.BIN'), os.path.join(dst_car, 'TEXTURES.BIN'))
    open(os.path.join(dst_car, 'VINYLS.BIN'), 'wb').close()
    print('  Copied CARS\\REGERA\\{GEOMETRY.BIN, TEXTURES.BIN, VINYLS.BIN}')

    # Run Binary
    r = subprocess.run([BIN_RUNNER, os.path.join(REG_DIR, 'install_regera.end'), target], capture_output=True, text=True)
    for line in (r.stdout + '\n' + r.stderr).splitlines():
        if any(k in line for k in ['FATAL', 'ERROR', 'SUCCESS', 'Errors', 'Saved']):
            print('  BIN:', line)
    if r.returncode != 0:
        print(r.stdout[-1500:], r.stderr[-1500:])
        raise RuntimeError('BinaryAutoRunner failed on REGERA')

    # Run VLT
    r2 = subprocess.run([sys.executable, RUN_NFSMS, vlt_path, target, '--allow-errors'], capture_output=True, text=True)
    for line in (r2.stdout + '\n' + r2.stderr).splitlines():
        if any(k in line for k in ['Executed:', 'ERR:', 'SUCCESS', 'Promoted']):
            print('  VLT:', line)
    if r2.returncode != 0:
        print(r2.stdout[-1500:], r2.stderr[-1500:])
        raise RuntimeError('run_nfsms failed on REGERA')

print('\nDONE! Standalone REGERA + NSX fix + all 115 Career car_unlocks installed in BOTH builds!')
