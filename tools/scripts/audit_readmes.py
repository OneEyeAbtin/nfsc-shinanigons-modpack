import os

unpacked = r'<PROJECT_ROOT>\Shinanigons\_unpacked'

def read_txt(path, max_chars=4500):
    try:
        with open(path, 'r', encoding='utf-8', errors='replace') as f:
            data = f.read()
        if len(data) > max_chars:
            return data[:max_chars] + f'\n... [TRUNCATED, total {len(data)} chars]'
        return data
    except Exception as e:
        return f'[ERROR reading {path}: {e}]'

readmes_batch1 = [
    r'unlimiter\Read Me.txt',
    r'extra options\Read Me.txt',
    r'extra options\Main Files\scripts\NFSCExtraOptionsSettings.ini',
    r'motion blur control\readme.txt',
    r'Infinite Autosculpt Sliders\README.txt',
    r'xinput\README.md',
    r'speed lines\SPEED_LINES_README.txt',
    r'style point\readme.txt',
    r'custom hud\readme.txt',
    r'NFS 2015 Speedo for Custom Hud mod\README.txt',
    r'improvement mod v2\Install.txt',
    r'improvement mod v2\Readme.txt',
    r'extended customization\readme.txt',
    r'remastered ui\ReadME.txt',
    r'hd vinyls\readme.txt',
    r'hd reflections\NFS HD Reflections\readme.txt',
    r'Aftermarket Aesthetics Fix\Read Me & Install.txt',
    r'anime wraps\readme.txt',
]

readmes_batch2 = [
    r'agera\AGERA MOD\Readme.txt',
    r'Lamborghini Terzo Millennio[+ADDON]\ADDON\Readme_ENG.txt',
    r'elongated automobile catalogue\EAC\00 car list.txt',
    r'elongated automobile catalogue\EAC\01 install requirements.txt',
    r'elongated automobile catalogue\EAC\02 install instructions.txt',
    r'mazda rx7\readme.txt',
    r'Mazda RX7RZ (ADDON) + Rocketbunny kit\RZ Version 2.0\read me.txt',
    r"Rybetasz's Addon Car Pack\rybetasz's car pack\readme.txt",
    r'Cyberdized Projekt\Main Files\readme.txt',
    r'Cyberdized Projekt\Miscellaneous\Custom Soundtracks List.txt',
    r'8K HDRI Skyboxes\ReadME.txt',
    r'scphysics\SpeedCarbonPHYSHZ\Readme.txt',
    r'scphysics\SpeedCarbonPHYSHZ\SpeedCarbonPhys.ini',
    r'carbon daytime rockport\CarbonDaytimeRockport\ReadMe.txt',
    r'carbon daytime rockport\CarbonDaytimeRockport\SpeedCarbonDaytime.ini',
    r'sunrise\readme.txt',
    r'time of night\readme.txt',
    r'next gen fx\READ-ME!!.txt',
]

import sys
batch = readmes_batch1 if (len(sys.argv) > 1 and sys.argv[1] == '1') else readmes_batch2
for rel in batch:
    p = os.path.join(unpacked, rel)
    print(f'\n================ {rel} ================')
    print(read_txt(p, 4500))
