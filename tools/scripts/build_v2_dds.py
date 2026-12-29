import os, io, struct, math
from PIL import Image, ImageEnhance, ImageDraw

V2_DIR = r"<SCRATCH_DIR>\tpf_v2_extracted"
VAN_DIR = r"<SCRATCH_DIR>\vanilla_check"
OUT_DODI = r"<SCRATCH_DIR>\v2_dodi_dds"
OUT_CYB  = r"<SCRATCH_DIR>\v2_cyb_dds"
os.makedirs(OUT_DODI, exist_ok=True)
os.makedirs(OUT_CYB, exist_ok=True)

def load_v2(hex_id):
    fp = os.path.join(V2_DIR, f"NFSC.EXE_{hex_id}.dds")
    return Image.open(fp).convert("RGBA")

def scale_rgb_preserve_lines(im, scale_factor):
    """Scale asphalt RGB gently while keeping bright white/yellow lane markings crisp."""
    if abs(scale_factor - 1.0) < 0.01:
        return im
    r, g, b, a = im.split()
    # Apply gentle linear scale to darker pixels (asphalt), keep bright pixels (>155) near original
    def make_lut(sf):
        lut = []
        for i in range(256):
            if i <= 140:
                v = int(round(i * sf))
            elif i >= 190:
                v = i
            else:
                t = (i - 140) / 50.0
                v = int(round(i * (sf * (1.0 - t) + 1.0 * t)))
            lut.append(max(0, min(255, v)))
        return lut
    lut = make_lut(scale_factor)
    return Image.merge("RGBA", (r.point(lut), g.point(lut), b.point(lut), a))

def scale_alpha(im, factor, lo=15, hi=220):
    r, g, b, a = im.split()
    lut = [max(lo, min(hi, int(round(i * factor)))) for i in range(256)]
    return Image.merge("RGBA", (r, g, b, a.point(lut)))

def save_dds_mipmapped(im, out_path, target_size, pf):
    im = im.convert("RGBA")
    if im.size != target_size:
        im = im.resize(target_size, Image.Resampling.LANCZOS)
    w, h = target_size
    fourcc = b'DXT5' if pf == 'DXT5' else b'DXT1'
    mips = []
    cw, ch = w, h
    cur = im
    while True:
        buf = io.BytesIO()
        cur.save(buf, format='DDS', pixel_format=pf)
        mips.append(buf.getvalue()[128:])
        if cw == 1 and ch == 1:
            break
        cw = max(1, cw >> 1)
        ch = max(1, ch >> 1)
        cur = im.resize((cw, ch), Image.Resampling.LANCZOS)
    flags = 0x1 | 0x2 | 0x4 | 0x1000 | 0x20000 | 0x80000
    hdr = bytearray(128)
    hdr[0:4] = b'DDS '
    struct.pack_into('<7I', hdr, 4, 124, flags, h, w, len(mips[0]), 0, len(mips))
    struct.pack_into('<II4s5I', hdr, 76, 32, 4, fourcc, 0, 0, 0, 0, 0)
    struct.pack_into('<I', hdr, 108, 0x401008)
    with open(out_path, 'wb') as f:
        f.write(hdr)
        for m in mips:
            f.write(m)

# Cache resized/harmonized base images so generation is super fast!
cache = {}
def get_v2(hex_id, rgb_scale=1.0, a_scale=1.0):
    key = (hex_id, round(rgb_scale, 3), round(a_scale, 3))
    if key not in cache:
        im = load_v2(hex_id)
        if rgb_scale != 1.0:
            im = scale_rgb_preserve_lines(im, rgb_scale)
        if a_scale != 1.0:
            im = scale_alpha(im, a_scale)
        cache[key] = im
    return cache[key]

# Build special composite textures:
# 1) ARC_CONCRETE_YELLOWCURB_01_D (512x128 DXT5): weathered wet yellow curb based on v2 concrete 0x80850FE0
def make_yellow_curb():
    base = load_v2("0x80850FE0").resize((512, 512), Image.Resampling.LANCZOS).crop((0, 0, 512, 128))
    r, g, b, a = base.split()
    # Top 48% brighter weathered yellow, bottom 52% shaded yellow curb face
    out = Image.new("RGBA", (512, 128))
    bpx = base.load()
    opx = out.load()
    for y in range(128):
        shade = 1.0 if y < 58 else (0.76 if y < 118 else 0.45)
        for x in range(512):
            cr, cg, cb, ca = bpx[x, y]
            lum = (cr + cg + cb) / (3.0 * 115.0)
            lum = max(0.35, min(1.35, lum))
            nr = int(min(255, 195 * lum * shade))
            ng = int(min(255, 148 * lum * shade))
            nb = int(min(255, 22  * lum * shade))
            na = max(25, min(90, int(ca * 0.85)))
            opx[x, y] = (nr, ng, nb, na)
    return out

# 2) TRN_PAVC_YL_01_D (512x2048 DXT5): v2 wet dark asphalt + crisp trolley tracks from vanilla + yellow line!
def make_pavc_yl():
    # Take v2 TRN_PAVB_YL_01_D (0xD1F1F835) as dark wet asphalt with yellow line, blend trolley rails from vanilla
    base = get_v2("0xD1F1F835", rgb_scale=1.08).resize((512, 2048), Image.Resampling.LANCZOS)
    van = Image.open(os.path.join(VAN_DIR, "TRN_PAVC_YL_01_D.png")).convert("RGBA").resize((512, 2048), Image.Resampling.LANCZOS)
    # In vanilla TRN_PAVC_YL_01_D (256x1024 vertical), the two bright steel rail strips are around x=14..18% and x=80..84%
    # Actually blend vanilla rail + center cobble gently (45%) over v2 base, keeping v2's crisp yellow edge line & alpha!
    bpx = base.load()
    vpx = van.load()
    out = base.copy()
    opx = out.load()
    for y in range(2048):
        for x in range(512):
            br, bg, bb, ba = bpx[x, y]
            vr, vg, vb, va = vpx[x, y]
            # Keep edge yellow line untouched (x < 48 or x > 464)
            if 55 < x < 455:
                # Steel rail highlight detection (neutral bright in vanilla)
                vlum = (vr + vg + vb) / 3.0
                if vlum > 95:
                    t = 0.72
                else:
                    t = 0.42
                opx[x, y] = (
                    int(br*(1-t) + vr*t*0.85),
                    int(bg*(1-t) + vg*t*0.85),
                    int(bb*(1-t) + vb*t*0.85),
                    ba
                )
    return out

# 3) Clean intersection tile (1024x1024 DXT5): blend 0x52BE5157 (4K smooth asphalt) with subtle puddle variation from 0x94B30B46
def make_intersection(target_scale=0.66):
    # 0x52BE5157 has meanRGB=120.7, meanA=60.8 -> scale RGB by 0.66 -> meanRGB~79, alpha by 1.32 -> meanA~80!
    base = get_v2("0x52BE5157", rgb_scale=target_scale, a_scale=1.32).resize((1024, 1024), Image.Resampling.LANCZOS)
    return base

# Complete mapping: (TextureName, source_im_fn, (W, H), pixel_format)
# Harmonization factors:
#   PAVB family (orig ~64)  -> rgb_scale=1.10 (~71)
#   PAVA family (orig ~78)  -> rgb_scale=0.98 (~76)
#   CONC family (orig ~89)  -> rgb_scale=0.88 (~78)
# Now ALL 3 road families sit tightly at RGB 71..78 with identical DXT5 puddle wetness alpha (~82..90) -> ZERO seams!
S_PAVB = 1.10
S_PAVA = 0.98
S_CONC = 0.88

specs_dodi = [
    # === PAVA ROADS (_D & _N) ===
    ("TRN_PAVA_WD_01_D",               lambda: get_v2("0xF57E7BC0", S_PAVA), (512, 2048), "DXT5"),
    ("TRN_PAVA_WD_01_N",               lambda: get_v2("0xBD54DBFC"),         (512, 2048), "DXT1"),
    ("TRN_PAVA_WL_01_D",               lambda: get_v2("0xB23C9ADB", S_PAVA), (512, 2048), "DXT5"),
    ("TRN_PAVA_WL_01_N",               lambda: get_v2("0xCF002C78"),         (512, 2048), "DXT1"),
    ("TRN_PAVA_YL_01_D",               lambda: get_v2("0xED3B6E69", S_PAVA), (512, 2048), "DXT5"),
    ("TRN_PAVA_YL_01_N",               lambda: get_v2("0x8E7E4053"),         (512, 2048), "DXT1"),
    ("TRN_PAVA_NL_01_D",               lambda: get_v2("0x94B30B46", S_PAVB), (512, 2048), "DXT5"),
    ("TRN_PAVA_NL_01_N",               lambda: get_v2("0x66802547"),         (512, 2048), "DXT1"),
    ("TRN_PAVA_CLEAN_01_D",            lambda: get_v2("0x94B30B46", S_PAVB), (512, 2048), "DXT5"),
    ("TRN_PAVA_CLEAN_01_N",            lambda: get_v2("0x66802547"),         (512, 2048), "DXT1"),
    ("TRN_PAVA_WDIAL_01_D",            lambda: get_v2("0xCC5303D4", S_PAVA), (512, 2048), "DXT5"),
    ("TRN_PAVA_WDIAL_01_N",            lambda: get_v2("0x140124F5"),         (512, 2048), "DXT1"),
    ("TRN_PAVA_YDIAL_01_D",            lambda: get_v2("0x5C0D0ECF", S_PAVA), (512, 2048), "DXT5"),
    ("TRN_PAVA_YDIAL_01_N",            lambda: get_v2("0xF174B07F"),         (512, 2048), "DXT1"),
    ("TRN_PAVA_PED_01_D",              lambda: get_v2("0x2267777C", S_PAVA), (512, 1024), "DXT5"),
    ("TRN_PAVA_PED_01_N",              lambda: get_v2("0x16443ADA"),         (512, 1024), "DXT1"),

    # === PAVB / CDPAVB / PAVC ROADS (_D & _N) ===
    ("TRN_PAVB_WD_01_D",               lambda: get_v2("0xB6D19796", S_PAVB), (512, 2048), "DXT5"),
    ("TRN_PAVB_WD_01_N",               lambda: get_v2("0x9998668C"),         (512, 2048), "DXT1"),
    ("TRN_PAVB_WD_02_D",               lambda: get_v2("0xB6D19796", S_PAVB), (512, 2048), "DXT5"),
    ("TRN_PAVB_WD_02_N",               lambda: get_v2("0x9998668C"),         (512, 2048), "DXT1"),
    ("TRN_PAVB_WL_01_D",               lambda: get_v2("0x15E70296", S_PAVB), (512, 2048), "DXT5"),
    ("TRN_PAVB_WL_01_N",               lambda: get_v2("0xCF002C78"),         (512, 2048), "DXT1"),
    ("TRN_PAVB_YL_01_D",               lambda: get_v2("0xD1F1F835", S_PAVB), (512, 2048), "DXT5"),
    ("TRN_PAVB_YL_01_N",               lambda: get_v2("0x062CE547"),         (512, 2048), "DXT1"),
    ("TRN_PAVB_NL_01_D",               lambda: get_v2("0x94B30B46", S_PAVB), (512, 2048), "DXT5"),
    ("TRN_PAVB_NL_01_N",               lambda: get_v2("0x66802547"),         (512, 2048), "DXT1"),
    ("TRN_PAVB_WDIAL_01_D",            lambda: get_v2("0xCC5303D4", S_PAVA), (512, 2048), "DXT5"),
    ("TRN_PAVB_WDIAL_01_N",            lambda: get_v2("0x140124F5"),         (512, 2048), "DXT1"),
    ("TRN_PAVB_YDIAL_01_D",            lambda: get_v2("0xFAB50E26", S_PAVB), (512, 2048), "DXT5"),
    ("TRN_PAVB_YDIAL_01_N",            lambda: get_v2("0xD23F7095"),         (512, 2048), "DXT1"),
    ("TRN_PAVB_PED_01_D",              lambda: get_v2("0xAA966577", S_PAVB), (512, 1024), "DXT5"),
    ("TRN_PAVB_PED_01_N",              lambda: get_v2("0x34F44675"),         (512, 1024), "DXT1"),
    ("TRN_CDPAVB_WD_01_D",             lambda: get_v2("0xB6D19796", S_PAVB), (512, 2048), "DXT5"),
    ("TRN_CDPAVB_WD_01_N",             lambda: get_v2("0x9998668C"),         (512, 2048), "DXT1"),
    ("TRN_CDPAVB_YL_01_D",             lambda: get_v2("0xD1F1F835", S_PAVB), (512, 2048), "DXT5"),
    ("TRN_CDPAVB_YL_01_N",             lambda: get_v2("0x062CE547"),         (512, 2048), "DXT1"),
    ("TRN_CDPAVB_WDIAL_01_D",          lambda: get_v2("0xCC5303D4", S_PAVA), (512, 2048), "DXT5"),
    ("TRN_CDPAVB_WDIAL_01_N",          lambda: get_v2("0x140124F5"),         (512, 2048), "DXT1"),
    ("TRN_PAVC_YL_01_D",               make_pavc_yl,                         (512, 2048), "DXT5"),
    ("TRN_PAVC_YL_01_N",               lambda: get_v2("0x48F62803"),         (512, 2048), "DXT1"),
    ("TRN_PAV_OLDCRACKED_01_D",        lambda: get_v2("0x94B30B46", S_PAVB), (512, 2048), "DXT5"),
    ("TRN_PAV_OLDCRACKED_01_N",        lambda: get_v2("0x66802547"),         (512, 2048), "DXT1"),
    ("TRT_PAVB_GRASSB_WL_01_D",        lambda: get_v2("0x15E70296", S_PAVB), (512, 2048), "DXT5"),
    ("TRT_PAVB_GRASSB_WL_01_N",        lambda: get_v2("0xCF002C78"),         (512, 2048), "DXT1"),

    # === CONCRETEHORIZCUT / CDCONCHORIZCUT / CDCONC / CONC ROADS (_D & _N) ===
    ("TRN_CONCRETEHORIZCUT_WD_01_D",   lambda: get_v2("0xE19FCCC4", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CONCRETEHORIZCUT_WD_01_N",   lambda: get_v2("0x7A645645"),         (512, 2048), "DXT1"),
    ("TRN_CONCRETEHORIZCUT_WL_01_D",   lambda: get_v2("0x4468E367", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CONCRETEHORIZCUT_WL_01_N",   lambda: get_v2("0xCF002C78"),         (512, 2048), "DXT1"),
    ("TRN_CONCRETEHORIZCUT_YL_01_D",   lambda: get_v2("0xF13E075B", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CONCRETEHORIZCUT_YL_01_N",   lambda: get_v2("0xDD6A1C02"),         (512, 2048), "DXT1"),
    ("TRN_CONCRETEHORIZCUT_NL_01_D",   lambda: get_v2("0xF5D3FD76", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CONCRETEHORIZCUT_NL_01_N",   lambda: get_v2("0x849F6358"),         (512, 2048), "DXT1"),
    ("TRN_CONCRETEHORIZCUT_WDIAL_01_D",lambda: get_v2("0xF8AEC2D2", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CONCRETEHORIZCUT_WDIAL_01_N",lambda: get_v2("0xCBAB0107"),         (512, 2048), "DXT1"),
    ("TRN_CONCRETEHORIZCUT_YDIAL_01_D",lambda: get_v2("0x2C8962DE", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CONCRETEHORIZCUT_YDIAL_01_N",lambda: get_v2("0xC0DCCD68"),         (512, 2048), "DXT1"),
    ("TRN_CONCRETEHORIZCUT_PED_01_D",  lambda: get_v2("0xAA966577", S_PAVB), (512, 1024), "DXT5"),
    ("TRN_CONCRETEHORIZCUT_PED_01_N",  lambda: get_v2("0x34F44675"),         (512, 1024), "DXT1"),
    ("TRN_CONCRETEHORIZCUT_BYBL_01_D", lambda: get_v2("0xF13E075B", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CONCRETEHORIZCUT_BYBL_01_N", lambda: get_v2("0xDD6A1C02"),         (512, 2048), "DXT1"),
    ("TRN_CDCONCHORIZCUT_WD_01_D",     lambda: get_v2("0xE19FCCC4", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CDCONCHORIZCUT_WD_01_N",     lambda: get_v2("0x7A645645"),         (512, 2048), "DXT1"),
    ("TRN_CDCONCHORIZCUT_WDIAL_01_D",  lambda: get_v2("0xAC6ACC61", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CDCONCHORIZCUT_WDIAL_01_N",  lambda: get_v2("0xCBAB0107"),         (512, 2048), "DXT1"),
    ("TRN_CDCONCHORIZCUT_BYBL_01_D",   lambda: get_v2("0xF13E075B", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CDCONCHORIZCUT_BYBL_01_N",   lambda: get_v2("0xDD6A1C02"),         (512, 2048), "DXT1"),
    ("TRN_CDCONC_WD_01_D",             lambda: get_v2("0xE19FCCC4", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CDCONC_WD_01_N",             lambda: get_v2("0x7A645645"),         (512, 2048), "DXT1"),
    ("TRN_CDCONC_WDIAL_01_D",          lambda: get_v2("0xAC6ACC61", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CDCONC_WDIAL_01_N",          lambda: get_v2("0xCBAB0107"),         (512, 2048), "DXT1"),
    ("TRN_CDCONC_YL_01_D",             lambda: get_v2("0xF13E075B", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CDCONC_YL_01_N",             lambda: get_v2("0xDD6A1C02"),         (512, 2048), "DXT1"),
    ("TRN_CDCONC_WLSHOULDER_01_D",     lambda: get_v2("0x4468E367", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CDCONC_WLSHOULDER_01_N",     lambda: get_v2("0xCF002C78"),         (512, 2048), "DXT1"),
    ("TRN_CDCONC_WLSHOULDER_02_D",     lambda: get_v2("0x4468E367", S_CONC), (256, 2048), "DXT5"),
    ("TRN_CDCONC_WLSHOULDER_02_N",     lambda: get_v2("0xCF002C78"),         (256, 2048), "DXT1"),
    ("TRN_CONC_WD_01_D",               lambda: get_v2("0xE19FCCC4", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CONC_WD_01_N",               lambda: get_v2("0x7A645645"),         (512, 2048), "DXT1"),
    ("TRN_CONC_WDIAL_01_D",            lambda: get_v2("0xF8AEC2D2", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CONC_WDIAL_01_N",            lambda: get_v2("0xCBAB0107"),         (512, 2048), "DXT1"),
    ("TRN_CONC_YL_01_D",               lambda: get_v2("0xF13E075B", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CONC_YL_01_N",               lambda: get_v2("0xDD6A1C02"),         (512, 2048), "DXT1"),
    ("TRN_CONC_WLSHOULDER_01_D",       lambda: get_v2("0x4468E367", S_CONC), (512, 2048), "DXT5"),
    ("TRN_CONC_WLSHOULDER_01_N",       lambda: get_v2("0xCF002C78"),         (512, 2048), "DXT1"),
    ("TRN_CONC_WLSHOULDER_02_D",       lambda: get_v2("0x4468E367", S_CONC), (256, 2048), "DXT5"),
    ("TRN_CONC_WLSHOULDER_02_N",       lambda: get_v2("0xCF002C78"),         (256, 2048), "DXT1"),

    # === DRIFT TRACKS ===
    ("TRN_PAV_DRIFTLINES_02_D",        lambda: get_v2("0x5AA56385", 0.78),   (512, 1024), "DXT5"),
    ("TRN_PAV_DRIFTLINES_02_N",        lambda: get_v2("0xC45D07CC"),         (512, 2048), "DXT1"),
    ("TRN_DRIFT_STARTLINE_01_D",       lambda: get_v2("0xE7FB0504"),         (512, 256),  "DXT5"),
    ("TRN_DRIFT_STARTLINE_01_N",       lambda: get_v2("0xC4C9EAD0"),         (512, 256),  "DXT1"),
    ("TRN_DRIFT_FINISHLINE_01_D",      lambda: get_v2("0x2D89B937"),         (512, 256),  "DXT5"),
    ("TRN_DRIFT_FINISHLINE_01_N",      lambda: get_v2("0xC4C9EAD0"),         (512, 256),  "DXT1"),
    ("TRS_PAV_DRIFT_02_D",             lambda: make_intersection(0.68),      (1024, 1024),"DXT5"),
    ("TRS_PAV_DRIFT_02_N",             lambda: get_v2("0x37E602AC"),         (1024, 1024),"DXT1"),

    # === INTERSECTIONS & PARKING LOTS (MATCHED BRIGHTNESS + DXT5 WET ALPHA) ===
    ("TRS_PAVA_INT_01_D",              lambda: make_intersection(0.64),      (1024, 1024),"DXT5"),
    ("TRS_PAVA_INT_01_N",              lambda: get_v2("0x37E602AC"),         (1024, 1024),"DXT1"),
    ("TRS_PAVB_INT_01_D",              lambda: make_intersection(0.60),      (1024, 1024),"DXT5"),
    ("TRS_PAVB_INT_01_N",              lambda: get_v2("0x37E602AC"),         (1024, 1024),"DXT1"),
    ("TRS_CONCRETEHORIZCUT_INT_01_D",  lambda: make_intersection(0.66),      (1024, 1024),"DXT5"),
    ("TRS_CONCRETEHORIZCUT_INT_01_N",  lambda: get_v2("0x37E602AC"),         (1024, 1024),"DXT1"),
    ("TRS_PAVA_01_D",                  lambda: make_intersection(0.64),      (512, 512),  "DXT5"),
    ("TRS_PAVA_01_N",                  lambda: get_v2("0x37E602AC"),         (512, 512),  "DXT1"),
    ("TRS_PAVPARKING_01_D",            lambda: make_intersection(0.64),      (1024, 512), "DXT5"),
    ("TRS_PAVPARKING_01_N",            lambda: get_v2("0x37E602AC"),         (1024, 512), "DXT1"),
    ("ARC_CONCRETE_PARKINGLOT_01_D",   lambda: make_intersection(0.66),      (512, 512),  "DXT5"),
    ("ARC_CONCRETE_PARKINGLOT_01_N",   lambda: get_v2("0x37E602AC"),         (512, 512),  "DXT1"),

    # === SIDEWALKS, PAVEMENTS, CURBS, COBBLES & STAIRS (100% UNIFIED v2!) ===
    ("TRN_SIDEWALKB_01_D",             lambda: get_v2("0x0A062155", 0.92),   (512, 2048), "DXT5"),
    ("TRN_SIDEWALKB_01_N",             lambda: get_v2("0x3FFFB0BD"),         (512, 2048), "DXT1"),
    ("TRN_SIDEWALK_CLEAN_01_D",        lambda: get_v2("0x80850FE0", 0.84),   (512, 2048), "DXT5"),
    ("TRN_SIDEWALK_CLEAN_01_N",        lambda: get_v2("0x90EE7692"),         (512, 2048), "DXT1"),
    ("TRN_TILE_SANTAFE_01_D",          lambda: get_v2("0x80850FE0", 0.84),   (512, 2048), "DXT5"),
    ("TRN_TILE_SANTAFE_01_N",          lambda: get_v2("0x97CB6483"),         (512, 2048), "DXT1"),
    ("ARC_CONCRETE_PAVEMENT_01_D",     lambda: get_v2("0x80850FE0", 0.84),   (512, 1024), "DXT5"),
    ("ARC_CONCRETE_YELLOWCURB_01_D",   make_yellow_curb,                     (512, 128),  "DXT5"),
    ("ARC_CONCRETE_YELLOWCURB_01_N",   lambda: get_v2("0x97CB6483"),         (256, 64),   "DXT1"),
    ("TRS_COBBLE_CIRCULARPATTERN_01_D",lambda: get_v2("0x4253C930", 1.25),   (1024, 1024),"DXT5"),
    ("TRS_COBBLE_CIRCULARPATTERN_01_N",lambda: get_v2("0x40E40FDE"),         (1024, 1024),"DXT1"),
    ("TRS_COBBLESTONE_01_D",           lambda: get_v2("0x4253C930", 1.25),   (1024, 1024),"DXT5"),
    ("TRS_COBBLESTONE_01_N",           lambda: get_v2("0x40E40FDE"),         (1024, 1024),"DXT1"),
    ("TRN_COBBLE_HERRINGBONE_01_D",    lambda: get_v2("0x570B1E94", 1.05, 0.55), (512, 2048), "DXT5"),
    ("TRN_COBBLE_HERRINGBONE_01_N",    lambda: get_v2("0x40E40FDE"),         (512, 2048), "DXT1"),
    ("ARC_CONCRETE_STAIRS_01_D",       lambda: get_v2("0x0A062155", 0.92),   (256, 128),  "DXT5"),
    ("ARC_CONCRETE_STAIRS_02_D",       lambda: get_v2("0x0A062155", 0.92),   (512, 512),  "DXT5"),
    ("ARC_CONCRETE_STAIRS_03_D",       lambda: get_v2("0x0A062155", 0.92),   (512, 512),  "DXT5"),
    ("ARC_STAIRS_CONCRETE_01_D",       lambda: get_v2("0x0A062155", 0.92),   (512, 256),  "DXT5"),
    ("ARC_STAIRS_CONCRETE_02_D",       lambda: get_v2("0x0A062155", 0.92),   (512, 256),  "DXT5"),

    # === SHOWROOM / GARAGE / CAR LOT FLOORS (EXACT v2 APEX!) ===
    ("CC_COBBLE_DRY",                  lambda: get_v2("0x4253C930"),         (1024, 1024),"DXT5"),
    ("MAIN_FLOOR_A",                   lambda: get_v2("0xC7335BA3"),         (1024, 1024),"DXT5"),
    ("MAIN_INLAY",                     lambda: get_v2("0x15F38BF6"),         (1024, 1024),"DXT5"),
    ("EXOTIC_FLOOR_A",                 lambda: get_v2("0xE948EEB2"),         (1024, 1024),"DXT5"),
    ("DS_DKGREY_PLATFORM",             lambda: get_v2("0xE19B4A69"),         (1024, 1024),"DXT5"),
    ("DS_HARDWOOD",                    lambda: get_v2("0x570B1E94"),         (1024, 1024),"DXT5"),
    ("GENERIC_FLOOR_A",                lambda: get_v2("0xAD91F2FA"),         (1024, 1024),"DXT5"),
    ("GENERIC_FLOOR_B",                lambda: get_v2("0xE77209AA"),         (1024, 1024),"DXT5"),
]

print(f"Generating {len(specs_dodi)} unified Dodi ApexTextures v2 DDS files...")
preview_items = []
for name, fn, sz, pf in specs_dodi:
    im = fn()
    out_fp = os.path.join(OUT_DODI, f"{name}.dds")
    save_dds_mipmapped(im, out_fp, sz, pf)
    if name.endswith("_D") and (name.startswith(("TRN_", "TRS_", "ARC_CONCRETE_PAV", "ARC_CONCRETE_YEL"))):
        preview_items.append((name, im, sz))

# Also generate darkened neon-wet sidewalk/curb/cobble additions for CyberpunkRoads
specs_cyb = [
    ("ARC_CONCRETE_PAVEMENT_01_D",   lambda: get_v2("0x80850FE0", 0.45, 1.35), (512, 1024), "DXT5"),
    ("ARC_CONCRETE_YELLOWCURB_01_D", lambda: scale_rgb_preserve_lines(make_yellow_curb(), 0.55), (512, 128), "DXT5"),
    ("ARC_CONCRETE_YELLOWCURB_01_N", lambda: get_v2("0x97CB6483"),             (256, 64),   "DXT1"),
    ("TRN_TILE_SANTAFE_01_D",        lambda: get_v2("0x80850FE0", 0.45, 1.35), (512, 2048), "DXT5"),
    ("TRN_TILE_SANTAFE_01_N",        lambda: get_v2("0x97CB6483"),             (512, 2048), "DXT1"),
    ("TRS_COBBLESTONE_01_D",         lambda: get_v2("0x4253C930", 0.65, 1.35), (1024, 1024),"DXT5"),
    ("TRS_COBBLESTONE_01_N",         lambda: get_v2("0x40E40FDE"),             (1024, 1024),"DXT1"),
]
for name, fn, sz, pf in specs_cyb:
    im = fn()
    save_dds_mipmapped(im, os.path.join(OUT_CYB, f"{name}.dds"), sz, pf)

# Build verification contact sheet of the new unified Dodi roads & sidewalks!
cols = 6
tw, th = 220, 140
rows = math.ceil(len(preview_items) / cols)
sheet = Image.new("RGB", (cols*tw, rows*th), (20, 20, 20))
draw = ImageDraw.Draw(sheet)
for i, (bn, im, sz) in enumerate(preview_items):
    r, c = divmod(i, cols)
    x, y = c*tw, r*th
    vis = im.convert("RGB")
    if vis.height > vis.width:
        vis = vis.transpose(Image.ROTATE_90)
    vis = vis.resize((tw-8, th-24), Image.Resampling.LANCZOS)
    sheet.paste(vis, (x+4, y+20))
    draw.text((x+4, y+4), bn[:30], fill=(160, 255, 160))

out_sheet = r"<SCRATCH_DIR>\dodi_unified_roads_sheet.jpg"
sheet.save(out_sheet, quality=88)
print(f"Done! Generated {len(specs_dodi)} Dodi DDS + {len(specs_cyb)} Cyberpunk DDS. Sheet: {out_sheet}")
