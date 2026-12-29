import os, re

SHADERS = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\reshade-shaders\Shaders"
CYB_SH  = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk\reshade-shaders\Shaders"

# Check if Cyberpunk has the exact same shaders as Dodi
d_fx = {}
for dp, _, fns in os.walk(SHADERS):
    for fn in fns:
        if fn.lower().endswith('.fx'):
            d_fx[fn.lower()] = os.path.join(dp, fn)

c_fx = set()
for dp, _, fns in os.walk(CYB_SH):
    for fn in fns:
        if fn.lower().endswith('.fx'):
            c_fx.add(fn.lower())

print(f"Dodi .fx count: {len(d_fx)}, Cyberpunk .fx count: {len(c_fx)}, missing in Cyb: {len(set(d_fx) - c_fx)}")

# Inspect exact technique names and uniform names for our key modern shaders!
want = [
    "quint_ssr.fx", "quint_mxao.fx", "quint_bloom.fx", "quint_lightroom.fx", "quint_sharp.fx", "quint_adof.fx",
    "pd80_01a_rt_correct_contrast.fx", "pd80_02_bloom.fx", "pd80_03_filmic_adaptation.fx", "pd80_03_shadows_midtones_highlights.fx",
    "pd80_04_color_balance.fx", "pd80_04_color_temperature.fx", "pd80_04_contrast_brightness_saturation.fx", "pd80_04_technicolor.fx",
    "pd80_06_chromatic_aberration.fx", "pd80_06_luma_sharpen.fx",
    "magicbloom.fx", "ambientlight.fx", "filmicpass.fx", "filmicanamorphsharpen.fx", "filmicsharpen.fx",
    "adaptivetonemapper.fx", "levels.fx", "curves.fx", "dpx.fx", "vibrance.fx", "colourfulness.fx",
    "technicolor2.fx", "clarity.fx", "cas.fx", "smaa.fx", "fxaa.fx", "deband.fx", "vignette.fx",
    "fakehdr.fx", "lumasharpen.fx", "adaptivesharpen.fx", "reflectivebumpmapping.fx", "neobloom.fx",
    "arcanebloom.fx", "tonemap.fx", "chromaticaberration.fx", "crt_yeetron.fx", "eyeadaption.fx", "liftgammagain.fx"
]

tech_re = re.compile(r'^\s*technique\s+(\w+)', re.M)
unif_re = re.compile(r'uniform\s+(?:float\d?|int\d?|bool)\s+(\w+)\s*<', re.M)

for w in want:
    if w in d_fx:
        txt = open(d_fx[w], 'r', errors='ignore').read()
        techs = tech_re.findall(txt)
        unifs = unif_re.findall(txt)[:14]
        print(f"  [OK  ] {os.path.basename(d_fx[w]):42s} techs={techs} unifs={unifs}")
    else:
        # find close match
        close = [os.path.basename(p) for k, p in d_fx.items() if w.split('_')[0] in k and w.split('.')[-2][-4:] in k]
        print(f"  [MISS] {w:42s} close={close[:3]}")
