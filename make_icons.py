"""Generate the app icons in public/icons/. Run once, or after changing the design:

    python3 make_icons.py

Needs Pillow (pip install pillow) and the Georgia font that ships with macOS.
"""
from PIL import Image, ImageDraw, ImageFont

ACCENT = (91, 42, 110)    # --accent #5B2A6E
GOLD = (224, 182, 74)     # dark-mode --gold #E0B64A
CREAM = (245, 244, 240)   # --ground #F5F4F0
FONT = '/System/Library/Fonts/Supplemental/Georgia.ttf'
OUT = 'public/icons/'


def draw(size, safe):
    """Purple tile with a cream "K" and a gold bowl line. `safe` is the fraction
    of the canvas the artwork may occupy (maskable icons get cropped to a circle)."""
    s = size * 4  # supersample, then downscale for smooth edges
    im = Image.new('RGB', (s, s), ACCENT)
    d = ImageDraw.Draw(im)
    box = s * safe
    font = ImageFont.truetype(FONT, int(box * 0.62))
    cx, cy = s / 2, s / 2 - box * 0.07
    d.text((cx, cy), 'K', font=font, fill=CREAM, anchor='mm')
    w = box * 0.56
    y = cy + box * 0.26
    d.arc([cx - w / 2, y - w * 0.34, cx + w / 2, y + w * 0.34], 15, 165, fill=GOLD, width=int(s * 0.022))
    return im.resize((size, size), Image.LANCZOS)


def rounded(im, radius_frac=0.22):
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, *im.size], radius=int(im.size[0] * radius_frac), fill=255)
    out = Image.new('RGBA', im.size, (0, 0, 0, 0))
    out.paste(im, mask=mask)
    return out


draw(192, 0.9).save(OUT + 'icon-192.png')
draw(512, 0.9).save(OUT + 'icon-512.png')
draw(512, 0.7).save(OUT + 'icon-maskable-512.png')
draw(180, 0.9).save(OUT + 'apple-touch-icon.png')  # iOS rounds the corners itself
rounded(draw(32, 1.0)).save(OUT + 'favicon-32.png')
print('icons written to', OUT)
