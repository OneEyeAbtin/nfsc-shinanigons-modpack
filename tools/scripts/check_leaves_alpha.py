import os, glob
from PIL import Image

d = r"<SCRATCH_DIR>\leaves_dodi"
for fp in sorted(glob.glob(os.path.join(d, "*.dds"))):
    bn = os.path.basename(fp)[:-4]
    if not bn.upper().startswith(("ORG_", "TUNER_")): continue
    im = Image.open(fp).convert("RGBA")
    a = im.getchannel("A")
    px = list(a.get_flattened_data()) if hasattr(a, "get_flattened_data") else list(a.getdata())
    # count exact 0, 1..20 (faint translucent box!), 21..230, 231..255
    n = len(px)
    c0 = sum(1 for v in px if v == 0)
    c_faint = sum(1 for v in px if 1 <= v <= 20)
    c_mid = sum(1 for v in px if 21 <= v <= 230)
    c_hi = sum(1 for v in px if v > 230)
    # check corner pixels
    corners = [im.getpixel((0,0))[3], im.getpixel((im.width-1,0))[3], im.getpixel((0,im.height-1))[3], im.getpixel((im.width-1,im.height-1))[3]]
    print(f"  {bn:38s} {im.width:4d}x{im.height:<4d} a==0:{100*c0/n:5.1f}%  1..20:{100*c_faint/n:5.1f}%  21..230:{100*c_mid/n:5.1f}%  >230:{100*c_hi/n:5.1f}%  corners={corners}")
