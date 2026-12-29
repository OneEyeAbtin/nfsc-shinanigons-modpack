import os, struct
# Check Nikki enum definitions for TextureAlphaUsageType & TextureAlphaBlendType by comparing bytes in DodiRemastered\TEXTURES.BIN vs RAW!
dodi = open(r"<PROJECT_ROOT>\Shinanigons\Shinanigons - Dodi\TRACKS\TexturePacks\DodiRemastered\TEXTURES.BIN", "rb").read()
raw  = open(r"<PROJECT_ROOT>\raw\Need for Speed Carbon\TRACKS\STREAML5RA.BUN", "rb").read()

for nm in ["ORG_TREE_POPLAR_01_D", "ORG_TREE_DEAD_02_D", "ORG_TREE_SPRING_01_D", "ORG_TREELINE_SPRING_01_D", "TRN_PAVA_WD_01_D", "TRN_PAVA_WD_01_N"]:
    i_d = dodi.find(nm.encode() + b'\x00')
    i_r = raw.find(nm.encode() + b'\x00')
    bd = dodi[i_d-89+50 : i_d-89+66].hex() if i_d != -1 else "NONE"
    br = raw[i_r-89+50  : i_r-89+66].hex() if i_r != -1 else "NONE"
    print(f"  {nm:28s}\n    RAW : {br}\n    DODI: {bd}")
