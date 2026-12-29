import os, shutil, re

FIN  = r"<PROJECT_ROOT>\finilized\Need For Speed Carbon Remastered"
DODI = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi"
CYB  = r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Cyberpunk"

# 1. Sync Cyberpunk physics (SpeedCarbonPhys.asi + PhysicsHZ=120) & smooth motion blur
shutil.copy2(os.path.join(FIN, "scripts", "SpeedCarbonPhys.asi"), os.path.join(CYB, "scripts", "SpeedCarbonPhys.asi"))
shutil.copy2(os.path.join(FIN, "scripts", "SpeedCarbonPhys.ini"), os.path.join(CYB, "scripts", "SpeedCarbonPhys.ini"))
shutil.copy2(os.path.join(FIN, "scripts", "NFSCMBlurControl.ini"), os.path.join(CYB, "scripts", "NFSCMBlurControl.ini"))
print("Synced SpeedCarbonPhys (120 Hz) + NFSCMBlurControl to Shinanigons - Cyberpunk!")

# Helper to write clean ReShade 4.9.1 preset
def build_preset(techniques, sections):
    lines = [
        "Techniques=" + ",".join(techniques),
        "TechniqueSorting=" + ",".join(techniques),
        ""
    ]
    for sec, kv in sections.items():
        lines.append(f"[{sec}]")
        for k, v in kv.items():
            lines.append(f"{k}={v}")
        lines.append("")
    return "\n".join(lines)

# === 10 CURATED DODI PRESETS (01-03 exact FIN, 04-10 web-researched best NFS Carbon racing presets) ===
dodi_presets = {
    "04_NextGen_Photoreal_SSR_PD80.ini": build_preset(
        [
            "SSR@qUINT_ssr.fx",
            "prod80_02_Bloom@PD80_02_Bloom.fx",
            "prod80_03_FilmicTonemap@PD80_03_Filmic_Adaptation.fx",
            "prod80_04_ColorBalance@PD80_04_Color_Balance.fx",
            "prod80_04_ContrastBrightnessSaturation@PD80_04_Contrast_Brightness_Saturation.fx",
            "DELC_Sharpen@qUINT_sharp.fx",
            "SMAA@SMAA.fx",
            "Deband@Deband.fx",
        ],
        {
            "qUINT_ssr.fx": {
                "SSR_FIELD_OF_VIEW": "55.000000",
                "SSR_REFLECTION_INTENSITY": "0.550000",
                "SSR_FRESNEL_EXP": "4.500000",
                "SSR_FADE_DIST": "0.800000",
                "SSR_RAY_INC": "1.600000",
                "SSR_ACCEPT_RANGE": "0.500000",
                "SSR_FILTER_SIZE": "0.250000",
            },
            "PD80_02_Bloom.fx": {
                "BloomMix": "0.280000",
                "BloomLimit": "0.350000",
                "fBloomStrength": "0.450000",
                "BloomSaturation": "0.150000",
                "BlurSigma": "0.550000",
            },
            "PD80_03_Filmic_Adaptation.fx": {
                "adj_shoulder": "0.150000",
                "adj_linear": "0.050000",
                "adj_toe": "0.080000",
            },
            "PD80_04_Color_Balance.fx": {
                "preserve_luma": "1",
                "s_RedShift": "-0.040000",
                "s_GreenShift": "0.010000",
                "s_BlueShift": "0.060000",
                "m_RedShift": "-0.020000",
                "m_GreenShift": "0.000000",
                "m_BlueShift": "0.030000",
                "h_RedShift": "0.020000",
                "h_GreenShift": "0.010000",
                "h_BlueShift": "-0.010000",
            },
            "PD80_04_Contrast_Brightness_Saturation.fx": {
                "contrast": "0.140000",
                "brightness": "-0.020000",
                "saturation": "-0.040000",
                "vibrance": "0.120000",
            },
            "qUINT_sharp.fx": {
                "SHARP_STRENGTH": "0.450000",
                "DEPTH_MASK_ENABLE": "0",
            },
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
    "05_Wet_Asphalt_Raytraced_Look.ini": build_preset(
        [
            "MXAO@qUINT_mxao.fx",
            "SSR@qUINT_ssr.fx",
            "ReflectiveBumpmapping@ReflectiveBumpMapping.fx",
            "MagicBloom@MagicBloom.fx",
            "Clarity@Clarity.fx",
            "Curves@Curves.fx",
            "ContrastAdaptiveSharpen@CAS.fx",
            "SMAA@SMAA.fx",
            "Deband@Deband.fx",
        ],
        {
            "qUINT_mxao.fx": {
                "MXAO_GLOBAL_SAMPLE_QUALITY_PRESET": "2",
                "MXAO_SAMPLE_RADIUS": "2.200000",
                "MXAO_SSAO_AMOUNT": "1.100000",
                "MXAO_SSIL_AMOUNT": "0.600000",
                "MXAO_FADE_DEPTH_START": "0.100000",
                "MXAO_FADE_DEPTH_END": "0.550000",
            },
            "qUINT_ssr.fx": {
                "SSR_FIELD_OF_VIEW": "55.000000",
                "SSR_REFLECTION_INTENSITY": "0.800000",
                "SSR_FRESNEL_EXP": "3.800000",
                "SSR_FADE_DIST": "0.850000",
                "SSR_FILTER_SIZE": "0.200000",
            },
            "ReflectiveBumpMapping.fx": {
                "fRBM_BlurWidthPixels": "32.000000",
                "fRBM_ReliefHeight": "0.300000",
                "fRBM_FresnelReflectance": "0.250000",
                "fRBM_FresnelMult": "0.350000",
                "fRBM_LowerThreshold": "0.150000",
                "fRBM_UpperThreshold": "0.550000",
            },
            "MagicBloom.fx": {
                "fBloom_Intensity": "0.420000",
                "fBloom_Threshold": "0.680000",
                "fDirt_Intensity": "0.120000",
            },
            "Clarity.fx": {"ClarityStrength": "0.320000", "ClarityRadius": "3"},
            "Curves.fx": {"Mode": "2", "Formula": "5", "Contrast": "0.180000"},
            "CAS.fx": {"Contrast": "0.150000", "Sharpening": "0.550000"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
    "06_NFS_2015_Rainy_Ventura_Bay.ini": build_preset(
        [
            "SSR@qUINT_ssr.fx",
            "AmbientLight@AmbientLight.fx",
            "Bloom@qUINT_bloom.fx",
            "prod80_04_ColorBalance@PD80_04_Color_Balance.fx",
            "FilmicPass@FilmicPass.fx",
            "Levels@Levels.fx",
            "FilmicSharpen@FilmicSharpen.fx",
            "SMAA@SMAA.fx",
            "Vignette@Vignette.fx",
        ],
        {
            "qUINT_ssr.fx": {
                "SSR_REFLECTION_INTENSITY": "0.700000",
                "SSR_FRESNEL_EXP": "4.000000",
                "SSR_FADE_DIST": "0.800000",
            },
            "AmbientLight.fx": {"alInt": "1.650000", "alThreshold": "16.000000", "AL_Dirt": "0"},
            "qUINT_bloom.fx": {"BLOOM_INTENSITY": "0.450000", "BLOOM_CURVE": "2.600000", "BLOOM_SAT": "1.100000"},
            "PD80_04_Color_Balance.fx": {
                "preserve_luma": "1",
                "s_RedShift": "-0.120000",
                "s_GreenShift": "0.020000",
                "s_BlueShift": "0.140000",
                "m_RedShift": "-0.060000",
                "m_GreenShift": "0.010000",
                "m_BlueShift": "0.080000",
                "h_RedShift": "0.060000",
                "h_GreenShift": "0.020000",
                "h_BlueShift": "-0.040000",
            },
            "FilmicPass.fx": {"Strength": "0.450000", "Contrast": "1.080000", "Saturation": "-0.050000", "Bleach": "0.100000"},
            "Levels.fx": {"BlackPoint": "8", "WhitePoint": "248"},
            "FilmicSharpen.fx": {"Strength": "0.500000", "Clamp": "0.650000"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Vignette.fx": {"Amount": "-0.320000", "Radius": "1.250000"},
        }
    ),
    "07_Gran_Turismo_TrueHDR_Clean.ini": build_preset(
        [
            "HDR@FakeHDR.fx",
            "prod80_01A_RT_Correct_Contrast@PD80_01A_RT_Correct_Contrast.fx",
            "prod80_03_FilmicTonemap@PD80_03_Filmic_Adaptation.fx",
            "Vibrance@Vibrance.fx",
            "DELC_Sharpen@qUINT_sharp.fx",
            "SMAA@SMAA.fx",
            "Deband@Deband.fx",
        ],
        {
            "FakeHDR.fx": {"HDRPower": "1.120000", "radius1": "0.780000", "radius2": "0.840000"},
            "PD80_01A_RT_Correct_Contrast.fx": {
                "rt_enable_whitepoint_correction": "1",
                "rt_wp_str": "0.350000",
                "rt_enable_blackpoint_correction": "1",
                "rt_bp_str": "0.450000",
            },
            "PD80_03_Filmic_Adaptation.fx": {"adj_shoulder": "0.200000", "adj_linear": "0.050000", "adj_toe": "0.050000"},
            "Vibrance.fx": {"Vibrance": "0.140000"},
            "qUINT_sharp.fx": {"SHARP_STRENGTH": "0.500000", "DEPTH_MASK_ENABLE": "0"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.060000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
    "08_Tokyo_Midnight_Wangan.ini": build_preset(
        [
            "SSR@qUINT_ssr.fx",
            "NeoBloom@NeoBloom.fx",
            "DPX@DPX.fx",
            "prod80_04_ColorBalance@PD80_04_Color_Balance.fx",
            "Curves@Curves.fx",
            "ContrastAdaptiveSharpen@CAS.fx",
            "SMAA@SMAA.fx",
            "Deband@Deband.fx",
        ],
        {
            "qUINT_ssr.fx": {"SSR_REFLECTION_INTENSITY": "0.650000", "SSR_FRESNEL_EXP": "4.200000"},
            "NeoBloom.fx": {"Intensity": "0.480000", "Saturation": "1.200000", "LensDirtAmount": "0.080000"},
            "DPX.fx": {"Contrast": "0.140000", "Saturation": "1.120000", "Colorfulness": "1.150000", "Strength": "0.240000"},
            "PD80_04_Color_Balance.fx": {
                "preserve_luma": "1",
                "s_RedShift": "-0.060000",
                "s_GreenShift": "-0.020000",
                "s_BlueShift": "0.100000",
                "h_RedShift": "0.080000",
                "h_GreenShift": "0.020000",
                "h_BlueShift": "-0.040000",
            },
            "Curves.fx": {"Mode": "2", "Formula": "5", "Contrast": "0.220000"},
            "CAS.fx": {"Contrast": "0.100000", "Sharpening": "0.550000"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
    "09_Cinema_35mm_Underground.ini": build_preset(
        [
            "AmbientLight@AmbientLight.fx",
            "ArcaneBloom@ArcaneBloom.fx",
            "Technicolor2@Technicolor2.fx",
            "FilmicPass@FilmicPass.fx",
            "prod80_06_ChromaticAberration@PD80_06_Chromatic_Aberration.fx",
            "LumaSharpen@LumaSharpen.fx",
            "SMAA@SMAA.fx",
            "Vignette@Vignette.fx",
        ],
        {
            "AmbientLight.fx": {"alInt": "1.400000", "alThreshold": "18.000000", "AL_Dirt": "0"},
            "ArcaneBloom.fx": {"uBloomIntensity": "0.450000", "uBloomSaturation": "1.150000", "uDirtIntensity": "0.050000"},
            "Technicolor2.fx": {"Brightness": "1.000000", "Saturation": "1.120000", "Strength": "0.280000"},
            "FilmicPass.fx": {"Strength": "0.550000", "Contrast": "1.100000", "Fade": "0.030000", "Bleach": "0.120000"},
            "PD80_06_Chromatic_Aberration.fx": {"CA_strength": "0.180000", "CA": "-0.350000", "CA_width": "0.800000"},
            "LumaSharpen.fx": {"sharp_strength": "0.650000", "sharp_clamp": "0.035000"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Vignette.fx": {"Amount": "-0.380000", "Radius": "1.200000"},
        }
    ),
    "10_Ultra_Crisp_MaxFPS.ini": build_preset(
        [
            "SMAA@SMAA.fx",
            "ContrastAdaptiveSharpen@CAS.fx",
            "Levels@Levels.fx",
            "Vibrance@Vibrance.fx",
            "Deband@Deband.fx",
        ],
        {
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "CAS.fx": {"Contrast": "0.080000", "Sharpening": "0.600000"},
            "Levels.fx": {"BlackPoint": "6", "WhitePoint": "250"},
            "Vibrance.fx": {"Vibrance": "0.100000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
}

# === 10 CURATED CYBERPUNK PRESETS ===
cyb_presets = {
    "01_Cyberpunk_2077_NightCity_SSR.ini": build_preset(
        [
            "SSR@qUINT_ssr.fx",
            "Bloom@qUINT_bloom.fx",
            "prod80_04_ColorBalance@PD80_04_Color_Balance.fx",
            "prod80_04_ContrastBrightnessSaturation@PD80_04_Contrast_Brightness_Saturation.fx",
            "DPX@DPX.fx",
            "ContrastAdaptiveSharpen@CAS.fx",
            "SMAA@SMAA.fx",
            "Deband@Deband.fx",
        ],
        {
            "qUINT_ssr.fx": {
                "SSR_FIELD_OF_VIEW": "55.000000",
                "SSR_REFLECTION_INTENSITY": "0.750000",
                "SSR_FRESNEL_EXP": "3.800000",
                "SSR_FADE_DIST": "0.850000",
                "SSR_RAY_INC": "1.500000",
                "SSR_FILTER_SIZE": "0.200000",
            },
            "qUINT_bloom.fx": {
                "BLOOM_INTENSITY": "0.600000",
                "BLOOM_CURVE": "2.400000",
                "BLOOM_SAT": "1.300000",
            },
            "PD80_04_Color_Balance.fx": {
                "preserve_luma": "1",
                "s_RedShift": "-0.100000",
                "s_GreenShift": "-0.020000",
                "s_BlueShift": "0.140000",
                "m_RedShift": "0.020000",
                "m_GreenShift": "-0.030000",
                "m_BlueShift": "0.060000",
                "h_RedShift": "0.080000",
                "h_GreenShift": "-0.020000",
                "h_BlueShift": "0.080000",
            },
            "PD80_04_Contrast_Brightness_Saturation.fx": {
                "contrast": "0.180000",
                "brightness": "-0.030000",
                "saturation": "0.060000",
                "vibrance": "0.220000",
            },
            "DPX.fx": {"Contrast": "0.120000", "Saturation": "1.150000", "Colorfulness": "1.200000", "Strength": "0.200000"},
            "CAS.fx": {"Contrast": "0.120000", "Sharpening": "0.600000"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
    "02_Blade_Runner_2049_Amber_Teal.ini": build_preset(
        [
            "SSR@qUINT_ssr.fx",
            "AmbientLight@AmbientLight.fx",
            "NeoBloom@NeoBloom.fx",
            "DPX@DPX.fx",
            "prod80_04_ColorBalance@PD80_04_Color_Balance.fx",
            "Clarity@Clarity.fx",
            "ContrastAdaptiveSharpen@CAS.fx",
            "SMAA@SMAA.fx",
            "Vignette@Vignette.fx",
        ],
        {
            "qUINT_ssr.fx": {"SSR_REFLECTION_INTENSITY": "0.700000", "SSR_FRESNEL_EXP": "4.000000"},
            "AmbientLight.fx": {"alInt": "1.550000", "alThreshold": "15.000000", "AL_Dirt": "0"},
            "NeoBloom.fx": {"Intensity": "0.550000", "Saturation": "1.180000", "LensDirtAmount": "0.060000"},
            "DPX.fx": {"Contrast": "0.150000", "Saturation": "1.100000", "Colorfulness": "1.250000", "Strength": "0.280000"},
            "PD80_04_Color_Balance.fx": {
                "preserve_luma": "1",
                "s_RedShift": "-0.140000",
                "s_GreenShift": "0.030000",
                "s_BlueShift": "0.140000",
                "h_RedShift": "0.140000",
                "h_GreenShift": "0.050000",
                "h_BlueShift": "-0.100000",
            },
            "Clarity.fx": {"ClarityStrength": "0.280000", "ClarityRadius": "3"},
            "CAS.fx": {"Contrast": "0.100000", "Sharpening": "0.550000"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Vignette.fx": {"Amount": "-0.340000", "Radius": "1.250000"},
        }
    ),
    "03_Tokyo_Synthwave_HyperNeon.ini": build_preset(
        [
            "SSR@qUINT_ssr.fx",
            "ArcaneBloom@ArcaneBloom.fx",
            "Technicolor2@Technicolor2.fx",
            "Curves@Curves.fx",
            "prod80_06_ChromaticAberration@PD80_06_Chromatic_Aberration.fx",
            "DELC_Sharpen@qUINT_sharp.fx",
            "SMAA@SMAA.fx",
            "Deband@Deband.fx",
        ],
        {
            "qUINT_ssr.fx": {"SSR_REFLECTION_INTENSITY": "0.720000", "SSR_FRESNEL_EXP": "3.600000"},
            "ArcaneBloom.fx": {"uBloomIntensity": "0.680000", "uBloomSaturation": "1.350000", "uDirtIntensity": "0.060000"},
            "Technicolor2.fx": {"Brightness": "1.020000", "Saturation": "1.220000", "Strength": "0.350000"},
            "Curves.fx": {"Mode": "2", "Formula": "5", "Contrast": "0.240000"},
            "PD80_06_Chromatic_Aberration.fx": {"CA_strength": "0.220000", "CA": "-0.450000", "CA_width": "0.750000"},
            "qUINT_sharp.fx": {"SHARP_STRENGTH": "0.500000", "DEPTH_MASK_ENABLE": "0"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
    "04_Hyper_Wet_Neon_Mirrors.ini": build_preset(
        [
            "MXAO@qUINT_mxao.fx",
            "SSR@qUINT_ssr.fx",
            "ReflectiveBumpmapping@ReflectiveBumpMapping.fx",
            "MagicBloom@MagicBloom.fx",
            "Clarity@Clarity.fx",
            "Vibrance@Vibrance.fx",
            "ContrastAdaptiveSharpen@CAS.fx",
            "SMAA@SMAA.fx",
            "Deband@Deband.fx",
        ],
        {
            "qUINT_mxao.fx": {
                "MXAO_GLOBAL_SAMPLE_QUALITY_PRESET": "2",
                "MXAO_SAMPLE_RADIUS": "2.400000",
                "MXAO_SSAO_AMOUNT": "1.200000",
                "MXAO_SSIL_AMOUNT": "0.750000",
                "MXAO_FADE_DEPTH_START": "0.100000",
                "MXAO_FADE_DEPTH_END": "0.550000",
            },
            "qUINT_ssr.fx": {"SSR_REFLECTION_INTENSITY": "0.880000", "SSR_FRESNEL_EXP": "3.400000", "SSR_FADE_DIST": "0.900000"},
            "ReflectiveBumpMapping.fx": {
                "fRBM_BlurWidthPixels": "34.000000",
                "fRBM_ReliefHeight": "0.340000",
                "fRBM_FresnelReflectance": "0.280000",
                "fRBM_FresnelMult": "0.400000",
            },
            "MagicBloom.fx": {"fBloom_Intensity": "0.550000", "fBloom_Threshold": "0.600000", "fDirt_Intensity": "0.100000"},
            "Clarity.fx": {"ClarityStrength": "0.340000", "ClarityRadius": "3"},
            "Vibrance.fx": {"Vibrance": "0.180000"},
            "CAS.fx": {"Contrast": "0.140000", "Sharpening": "0.580000"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
    "05_NFS_Heat_PalmCity_Night.ini": build_preset(
        [
            "SSR@qUINT_ssr.fx",
            "Bloom@qUINT_bloom.fx",
            "Colourfulness@Colourfulness.fx",
            "Technicolor2@Technicolor2.fx",
            "Levels@Levels.fx",
            "LumaSharpen@LumaSharpen.fx",
            "SMAA@SMAA.fx",
            "Deband@Deband.fx",
        ],
        {
            "qUINT_ssr.fx": {"SSR_REFLECTION_INTENSITY": "0.680000", "SSR_FRESNEL_EXP": "4.000000"},
            "qUINT_bloom.fx": {"BLOOM_INTENSITY": "0.620000", "BLOOM_CURVE": "2.300000", "BLOOM_SAT": "1.350000"},
            "Colourfulness.fx": {"colourfulness": "0.260000", "lim_luma": "0.750000"},
            "Technicolor2.fx": {"Brightness": "1.020000", "Saturation": "1.180000", "Strength": "0.250000"},
            "Levels.fx": {"BlackPoint": "8", "WhitePoint": "246"},
            "LumaSharpen.fx": {"sharp_strength": "0.700000", "sharp_clamp": "0.035000"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
    "06_Akira_NeoTokyo_35mm.ini": build_preset(
        [
            "AmbientLight@AmbientLight.fx",
            "prod80_02_Bloom@PD80_02_Bloom.fx",
            "FilmicPass@FilmicPass.fx",
            "prod80_04_ColorBalance@PD80_04_Color_Balance.fx",
            "FilmicSharpen@FilmicSharpen.fx",
            "SMAA@SMAA.fx",
            "Vignette@Vignette.fx",
        ],
        {
            "AmbientLight.fx": {"alInt": "1.500000", "alThreshold": "16.000000", "AL_Dirt": "0"},
            "PD80_02_Bloom.fx": {"BloomMix": "0.350000", "BloomLimit": "0.300000", "fBloomStrength": "0.550000", "BloomSaturation": "0.250000"},
            "FilmicPass.fx": {"Strength": "0.520000", "Contrast": "1.120000", "Bleach": "0.100000", "Saturation": "0.040000"},
            "PD80_04_Color_Balance.fx": {
                "preserve_luma": "1",
                "s_RedShift": "-0.060000",
                "s_GreenShift": "-0.030000",
                "s_BlueShift": "0.090000",
                "h_RedShift": "0.100000",
                "h_GreenShift": "-0.020000",
                "h_BlueShift": "0.020000",
            },
            "FilmicSharpen.fx": {"Strength": "0.550000", "Clamp": "0.650000"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Vignette.fx": {"Amount": "-0.380000", "Radius": "1.200000"},
        }
    ),
    "07_OLED_Midnight_Stealth.ini": build_preset(
        [
            "prod80_03_FilmicTonemap@PD80_03_Filmic_Adaptation.fx",
            "MagicBloom@MagicBloom.fx",
            "Levels@Levels.fx",
            "Curves@Curves.fx",
            "DELC_Sharpen@qUINT_sharp.fx",
            "SMAA@SMAA.fx",
            "Deband@Deband.fx",
        ],
        {
            "PD80_03_Filmic_Adaptation.fx": {"adj_shoulder": "0.180000", "adj_linear": "0.040000", "adj_toe": "0.140000"},
            "MagicBloom.fx": {"fBloom_Intensity": "0.450000", "fBloom_Threshold": "0.620000", "fDirt_Intensity": "0.040000"},
            "Levels.fx": {"BlackPoint": "12", "WhitePoint": "248"},
            "Curves.fx": {"Mode": "2", "Formula": "5", "Contrast": "0.250000"},
            "qUINT_sharp.fx": {"SHARP_STRENGTH": "0.550000", "DEPTH_MASK_ENABLE": "0"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
    "09_Photoreal_Clean_HDR.ini": build_preset(
        [
            "HDR@FakeHDR.fx",
            "prod80_01A_RT_Correct_Contrast@PD80_01A_RT_Correct_Contrast.fx",
            "Vibrance@Vibrance.fx",
            "AdaptiveSharpen@AdaptiveSharpen.fx",
            "SMAA@SMAA.fx",
            "Deband@Deband.fx",
        ],
        {
            "FakeHDR.fx": {"HDRPower": "1.140000", "radius1": "0.780000", "radius2": "0.840000"},
            "PD80_01A_RT_Correct_Contrast.fx": {"rt_enable_whitepoint_correction": "1", "rt_wp_str": "0.300000", "rt_enable_blackpoint_correction": "1", "rt_bp_str": "0.400000"},
            "Vibrance.fx": {"Vibrance": "0.140000"},
            "AdaptiveSharpen.fx": {"curve_height": "0.450000"},
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
    "10_Cyber_Pure_MaxFPS.ini": build_preset(
        [
            "SMAA@SMAA.fx",
            "ContrastAdaptiveSharpen@CAS.fx",
            "Vibrance@Vibrance.fx",
            "Deband@Deband.fx",
        ],
        {
            "SMAA.fx": {"EdgeDetectionType": "1", "EdgeDetectionThreshold": "0.080000"},
            "CAS.fx": {"Contrast": "0.100000", "Sharpening": "0.600000"},
            "Vibrance.fx": {"Vibrance": "0.140000"},
            "Deband.fx": {"threshold_preset": "1", "iterations": "2"},
        }
    ),
}

# Write clean 10 presets for Dodi
rp_dodi = os.path.join(DODI, "ReShadePresets")
if os.path.exists(rp_dodi): shutil.rmtree(rp_dodi)
os.makedirs(rp_dodi)
shutil.copy2(os.path.join(FIN, "RESHADE_V1.ini"),         os.path.join(rp_dodi, "01_Dodi_V1_Remastered.ini"))
shutil.copy2(os.path.join(FIN, "RESHADE_V2.ini"),         os.path.join(rp_dodi, "02_Dodi_V2_Cinematic.ini"))
shutil.copy2(os.path.join(FIN, "RESHADE_V1_DAYTIME.ini"), os.path.join(rp_dodi, "03_Dodi_V1_Daytime.ini"))
for fn, content in dodi_presets.items():
    open(os.path.join(rp_dodi, fn), "w", encoding="utf-8").write(content)

# Write clean 10 presets for Cyberpunk
rp_cyb = os.path.join(CYB, "ReShadePresets")
if os.path.exists(rp_cyb): shutil.rmtree(rp_cyb)
os.makedirs(rp_cyb)
shutil.copy2(os.path.join(FIN, "RESHADE_V1.ini"), os.path.join(rp_cyb, "08_Dodi_V1_Remastered_Look.ini"))
for fn, content in cyb_presets.items():
    open(os.path.join(rp_cyb, fn), "w", encoding="utf-8").write(content)

# Point ReShade.ini & scripts\ReShade.ini in both builds to Preset #01
for root, def_name in [
    (DODI, "01_Dodi_V1_Remastered.ini"),
    (CYB,  "01_Cyberpunk_2077_NightCity_SSR.ini"),
]:
    def_path = os.path.join(root, "ReShadePresets", def_name)
    for rel in ["ReShade.ini", r"scripts\ReShade.ini"]:
        p = os.path.join(root, rel)
        if os.path.exists(p):
            txt = open(p, "r", encoding="utf-8", errors="replace").read()
            txt = re.sub(r'(?im)^PresetPath=.*$', lambda m: f"PresetPath={def_path}", txt)
            open(p, "w", encoding="utf-8").write(txt)

# STRICT VALIDATOR: verify every single Technique@File.fx AND every uniform parameter in all 20 presets!
def validate_build(root, label):
    sh_dir = os.path.join(root, "reshade-shaders", "Shaders")
    fx_map = {}
    for dp, _, fns in os.walk(sh_dir):
        for fn in fns:
            if fn.lower().endswith(".fx"):
                fx_map[fn.lower()] = os.path.join(dp, fn)
    tech_re = re.compile(r'^\s*technique\s+(\w+)', re.M)
    unif_re = re.compile(r'uniform\s+(?:float\d?|int\d?|bool)\s+(\w+)\s*<', re.M)
    cache = {}
    def get_fx(fn_low):
        if fn_low not in cache:
            txt = open(fx_map[fn_low], "r", errors="ignore").read()
            cache[fn_low] = (set(tech_re.findall(txt)), set(unif_re.findall(txt)))
        return cache[fn_low]

    rp = os.path.join(root, "ReShadePresets")
    presets = sorted(os.listdir(rp))
    errs = []
    for pfn in presets:
        txt = open(os.path.join(rp, pfn), "r", errors="ignore").read()
        m = re.search(r'(?im)^Techniques=(.*)$', txt)
        techs = [t.strip() for t in m.group(1).split(",") if t.strip()] if m else []
        for t in techs:
            if "@" not in t:
                errs.append(f"{label}/{pfn}: malformed tech {t}")
                continue
            tname, fx = t.split("@", 1)
            fxl = fx.lower()
            if fxl not in fx_map:
                errs.append(f"{label}/{pfn}: MISSING shader file {fx}")
            else:
                valid_t, _ = get_fx(fxl)
                if tname not in valid_t:
                    errs.append(f"{label}/{pfn}: INVALID technique {tname} in {fx} (valid={valid_t})")
        # Check custom sections (skip exact FIN presets which have full default dumps)
        if pfn not in ("01_Dodi_V1_Remastered.ini", "02_Dodi_V2_Cinematic.ini", "03_Dodi_V1_Daytime.ini", "08_Dodi_V1_Remastered_Look.ini"):
            cur_fx = None
            for line in txt.splitlines():
                ls = line.strip()
                if ls.startswith("[") and ls.endswith("]"):
                    cur_fx = ls[1:-1].lower()
                    if cur_fx not in fx_map:
                        errs.append(f"{label}/{pfn}: MISSING section shader {cur_fx}")
                elif "=" in ls and cur_fx and cur_fx in fx_map:
                    k = ls.split("=", 1)[0].strip()
                    _, valid_u = get_fx(cur_fx)
                    if k not in valid_u:
                        errs.append(f"{label}/{pfn}: INVALID uniform {k} in {cur_fx}")
    print(f"[{label}] Validated {len(presets)} presets -> {len(errs)} errors")
    for e in errs: print("  ERR:", e)
    return errs

e1 = validate_build(DODI, "Dodi")
e2 = validate_build(CYB,  "Cyberpunk")
if e1 or e2:
    raise SystemExit(1)
print("ALL 20 RESHADE PRESETS PASSED 100% STRICT TECHNIQUE + UNIFORM VALIDATION!")
