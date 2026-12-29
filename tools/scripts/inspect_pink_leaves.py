import os, struct
from PIL import Image, ImageDraw

# Check vanilla STREAML5RA.BUN exact TextureInfo flags for ORG_TREE_SPRING_01_D
raw = open(r"<PROJECT_ROOT>\raw\Need for Speed Carbon\TRACKS\STREAML5RA.BUN", "rb").read()
for target in ["ORG_TREE_SPRING_01_D", "ORG_TREE_SPRING_02_D", "ORG_BUSH_SPRING_02_D", "ORG_TREE_SPRINGFLOWERS_01_D", "ORG_TREELINE_SPRING_01_D", "ORG_TREE_POPLAR_01_D"]:
    idx = raw.find(target.encode() + b'\x00')
    if idx != -1:
        base = idx - 89
        # In Carbon TextureInfo: check bytes +56..+72
        # Let's compare with Nikki: earlier we saw +40=W, +42=H, +44=Log2W, +45=Log2H, +46=Mips
        # Let's print +46..+64!
        b = raw[base+46:base+64]
        print(f"RAW {target:32s}: +46..+63 = {b.hex()}  (+53={raw[base+53]} +54={raw[base+54]} +55={raw[base+55]} +56={raw[base+56]} +57={raw[base+57]})")

# Render visual sheet of pink-leaf textures (RGB on dark bg + Alpha channel + boosted alpha > 0 check!)
d = r"<SCRATCH_DIR>\leaves_dodi"
names = ["ORG_TREE_SPRING_01_D", "ORG_TREE_SPRING_02_D", "ORG_BUSH_SPRING_02_D", "ORG_TREE_SPRINGFLOWERS_01_D", "ORG_TREELINE_SPRING_01_D", "ORG_BUSH_ROSE_01_D"]
sheet = Image.new("RGB", (600, len(names)*200), (20, 20, 20))
draw = ImageDraw.Draw(sheet)
for i, nm in enumerate(names):
    im = Image.open(os.path.join(d, nm + ".dds")).convert("RGBA")
    rgb = im.convert("RGB").resize((190, 175), Image.LANCZOS)
    alp = im.getchannel("A").resize((190, 175), Image.LANCZOS).convert("RGB")
    # Boosted alpha: ANY pixel with alpha > 0 shown as bright magenta!
    a_raw = im.getchannel("A")
    boost = a_raw.point(lambda v: 255 if v > 0 else 0).resize((190, 175), Image.NEAREST)
    boost_rgb = Image.merge("RGB", (boost, Image.new("L", boost.size, 0), boost))
    y = i * 200
    sheet.paste(rgb, (5, y+20))
    sheet.paste(alp, (205, y+20))
    sheet.paste(boost_rgb, (405, y+20))
    draw.text((5, y+3), f"{nm} (RGB | Alpha | Any a>0)", fill=(255,255,150))

out = r"<SCRATCH_DIR>\leaves_check.jpg"
sheet.save(out, quality=90)
print("Saved", out)
