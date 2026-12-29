import os, glob, struct
from PIL import Image

luts_dir = r'<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\FX\TEXTURES\LUTs'
dds_files = sorted(glob.glob(os.path.join(luts_dir, '*.dds')))
assert len(dds_files) == 21, f'Expected 21 LUTs, got {len(dds_files)}'

names = [os.path.splitext(os.path.basename(p))[0] for p in dds_files]
atlas = Image.new('RGBA', (1024, 32 * len(dds_files)))
atlas_px = atlas.load()

for idx, p in enumerate(dds_files):
    with open(p, 'rb') as f:
        hdr = f.read(128)
        h, w = struct.unpack_from('<II', hdr, 12)
        assert (w, h) == (32, 1024), f'{p}: unexpected {w}x{h}'
        raw = f.read(32 * 1024 * 4)
    y_base = idx * 32
    for b in range(32):
        x_base = b * 32
        for y in range(32):
            src_y = b * 32 + y
            row_off = src_y * 32 * 4
            for x in range(32):
                o = row_off + x * 4
                B, G, R, A = raw[o], raw[o+1], raw[o+2], raw[o+3]
                atlas_px[x_base + x, y_base + y] = (R, G, B, 255)

vi = names.index('VANILLA')
print(
    'VANILLA check (0,0)=', atlas.getpixel((0, vi*32)),
    '(31,0)=', atlas.getpixel((31, vi*32)),
    '(0,31)=', atlas.getpixel((0, vi*32+31)),
    '(992,0)=', atlas.getpixel((992, vi*32)),
    '(1023,31)=', atlas.getpixel((1023, vi*32+31))
)

ui_items = '\\0'.join(names) + '\\0'
fx_code = f'''// NFSC 21-LUT Filter Pack for ReShade (converted from NFSC LUT FILTER PACK)
#include "ReShadeUI.fxh"
#include "ReShade.fxh"

#define NFSC_LUT_TILESIZE 32
#define NFSC_LUT_TILEAMOUNT 32
#define NFSC_LUT_COUNT {len(names)}

uniform int fNFSC_LutSelector <
\tui_type = "combo";
\tui_items = "{ui_items}";
\tui_label = "NFSC LUT Filter";
\tui_tooltip = "Select one of the 21 NFSC LUT color grading filters.";
> = 0;

uniform float fNFSC_LutChroma < __UNIFORM_SLIDER_FLOAT1
\tui_min = 0.00; ui_max = 1.00;
\tui_label = "LUT Chroma Strength";
> = 1.00;

uniform float fNFSC_LutLuma < __UNIFORM_SLIDER_FLOAT1
\tui_min = 0.00; ui_max = 1.00;
\tui_label = "LUT Luma Strength";
> = 1.00;

texture texNFSCLutPack < source = "NFSC_LUT_Pack_21.png"; >
{{
\tWidth = NFSC_LUT_TILESIZE * NFSC_LUT_TILEAMOUNT;
\tHeight = NFSC_LUT_TILESIZE * NFSC_LUT_COUNT;
\tFormat = RGBA8;
}};
sampler SamplerNFSCLutPack {{ Texture = texNFSCLutPack; }};

void PS_NFSC_LUT_Pack(float4 vpos : SV_Position, float2 texcoord : TEXCOORD, out float4 res : SV_Target0)
{{
\tfloat4 color = tex2D(ReShade::BackBuffer, texcoord.xy);
\tfloat2 texelsize = 1.0 / NFSC_LUT_TILESIZE;
\ttexelsize.x /= NFSC_LUT_TILEAMOUNT;

\tfloat3 lutcoord = float3((color.xy * NFSC_LUT_TILESIZE - color.xy + 0.5) * texelsize.xy, color.z * NFSC_LUT_TILESIZE - color.z);
\tlutcoord.y /= NFSC_LUT_COUNT;
\tlutcoord.y += (float(fNFSC_LutSelector) / NFSC_LUT_COUNT);
\tfloat lerpfact = frac(lutcoord.z);
\tlutcoord.x += (lutcoord.z - lerpfact) * texelsize.y;

\tfloat3 lutcolor = lerp(
\t\ttex2D(SamplerNFSCLutPack, lutcoord.xy).xyz,
\t\ttex2D(SamplerNFSCLutPack, float2(lutcoord.x + texelsize.y, lutcoord.y)).xyz,
\t\tlerpfact
\t);

\tfloat lenOrig = max(length(color.xyz), 0.0001);
\tfloat lenLut  = max(length(lutcolor.xyz), 0.0001);
\tcolor.xyz = lerp(color.xyz / lenOrig, lutcolor.xyz / lenLut, fNFSC_LutChroma) * lerp(lenOrig, lenLut, fNFSC_LutLuma);

\tres = float4(saturate(color.xyz), 1.0);
}}

technique NFSC_LUT_Pack
{{
\tpass LUT_Apply
\t{{
\t\tVertexShader = PostProcessVS;
\t\tPixelShader = PS_NFSC_LUT_Pack;
\t}}
}}
'''

pretty = {
    'AMBERGLOW': 'AmberGlow', 'CINEMATICTONE': 'CinematicTone', 'CLASSICFADE': 'ClassicFade',
    'COLORPOP': 'ColorPop', 'DRAMATICVIBE': 'DramaticVibe', 'HDR': 'HDR',
    'MATRIXDARK': 'MatrixDark', 'MATRIXLIGHT': 'MatrixLight', 'MONOCHROME': 'Monochrome',
    'PISSFILTER': 'MW2005_PissFilter', 'RETEX': 'Retex', 'RICHFADE': 'RichFade',
    'SANDSTORM': 'Sandstorm', 'SUMMERCONTRAST': 'SummerContrast', 'SUMMERFADE': 'SummerFade',
    'TEALORANGE': 'TealOrange', 'THRILLER': 'Thriller', 'URBANMOTION': 'UrbanMotion',
    'VANILLA': 'Vanilla', 'VERDANTTONE': 'VerdantTone', 'VIVID': 'Vivid'
}

for build in ['Dodi', 'Cyberpunk']:
    root = rf'<PROJECT_ROOT>\Shinanigons\Shinanigons - {build}'
    atlas_path = os.path.join(root, 'reshade-shaders', 'Textures', 'NFSC_LUT_Pack_21.png')
    fx_path = os.path.join(root, 'reshade-shaders', 'Shaders', 'NFSC_LUT_Pack.fx')
    atlas.save(atlas_path)
    with open(fx_path, 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(fx_code)

    presets_dir = os.path.join(root, 'ReShadePresets')
    for idx, n in enumerate(names):
        pnum = 11 + idx
        pname = f'{pnum:02d}_LUT_{pretty[n]}.ini'
        pcontent = f'''PreprocessorDefinitions=
Techniques=NFSC_LUT_Pack@NFSC_LUT_Pack.fx,MagicBloom@MagicBloom.fx,FilmicSharpen@FilmicSharpen.fx,SMAA@SMAA.fx,Deband@Deband.fx
TechniqueSorting=NFSC_LUT_Pack@NFSC_LUT_Pack.fx,MagicBloom@MagicBloom.fx,FilmicSharpen@FilmicSharpen.fx,SMAA@SMAA.fx,Deband@Deband.fx

[NFSC_LUT_Pack.fx]
fNFSC_LutSelector={idx}
fNFSC_LutChroma=1.000000
fNFSC_LutLuma=1.000000

[MagicBloom.fx]
fBloom_Intensity=0.350000
fBloom_Threshold=2.200000

[FilmicSharpen.fx]
Strength=25.000000
Clamp=0.650000

[SMAA.fx]
EdgeDetectionThreshold=0.100000
MaxSearchSteps=32

[Deband.fx]
Threshold=0.004000
'''
        with open(os.path.join(presets_dir, pname), 'w', encoding='utf-8', newline='\r\n') as f:
            f.write(pcontent)

    # Fix World Map SSR car-silhouette ghosting on everyday presets (keep SSR ONLY on dedicated photo-mode SSR showcase!)
    keep_ssr = {'05_Wet_Asphalt_Raytraced_Look.ini', '04_Hyper_Wet_Neon_Mirrors.ini'}
    ssr_removed = 0
    for ini_path in sorted(glob.glob(os.path.join(presets_dir, '*.ini'))):
        bn = os.path.basename(ini_path)
        if bn in keep_ssr:
            continue
        with open(ini_path, 'r', encoding='utf-8', errors='ignore') as f:
            txt = f.read()
        if 'SSR@qUINT_ssr.fx' in txt:
            new_txt = txt.replace(',SSR@qUINT_ssr.fx', '').replace('SSR@qUINT_ssr.fx,', '').replace('SSR@qUINT_ssr.fx', '')
            with open(ini_path, 'w', encoding='utf-8', newline='\r\n') as f:
                f.write(new_txt)
            ssr_removed += 1
    total_presets = len(glob.glob(os.path.join(presets_dir, '*.ini')))
    print(f'[{build}] Built 1024x672 LUT atlas + NFSC_LUT_Pack.fx + 21 LUT presets (total={total_presets} presets) | Removed World-Map-ghosting qUINT_ssr from {ssr_removed} everyday presets!')
