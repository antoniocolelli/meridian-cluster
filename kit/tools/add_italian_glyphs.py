"""Add the Latin-1 letters Italian needs to the kit's baked Ubuntu atlases.

Existing ASCII glyphs stay as they are. Missing letters from U+00C0 to U+00FF
are rendered from the matching Ubuntu TTF and packed under the current atlas.
A cacheKey keeps the renderer from reusing an older atlas of the same family.
"""
from __future__ import print_function

import base64
import json
import os
import sys
import zlib

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, 'runtime', 'fonts')
TTF_DIR = os.environ.get('ITALIAN_FONT_DIR') or os.path.join(os.environ.get('TEMP', '/tmp'), 'ubuntu-fonts')
FAMILIES = {
    'label': 'Ubuntu-Regular.ttf',
    'bold': 'Ubuntu-Bold.ttf',
    'light': 'Ubuntu-Light.ttf',
    'num': 'Ubuntu-Medium.ttf',
}
NEED = list(range(0xC0, 0x100))
GAP = 1
CACHE = 'it-latin1'


def ttf_path(name):
    path = os.path.join(TTF_DIR, name)
    if not os.path.isfile(path):
        raise SystemExit('missing font: ' + path)
    return path


def pixel_size(ttf, ascent):
    """Pick the Pillow size whose ascent matches the baked atlas."""
    best, err = 8, 1e9
    for size in range(8, 220):
        font = ImageFont.truetype(ttf, size)
        got = font.getmetrics()[0]
        d = abs(got - ascent)
        if d < err:
            best, err = size, d
        if got > ascent + 2 and size > 12:
            break
    return best


def render(font, ch, ascent):
    bbox = font.getbbox(ch)
    if not bbox:
        return None
    x0, y0, x1, y1 = bbox
    w, h = max(1, x1 - x0), max(1, y1 - y0)
    im = Image.new('L', (w, h), 0)
    ImageDraw.Draw(im).text((-x0, -y0), ch, font=font, fill=255)
    adv = font.getlength(ch) if hasattr(font, 'getlength') else font.getsize(ch)[0]
    return {
        'im': im, 'w': w, 'h': h,
        'ox': x0, 'oy': y0 - ascent,
        'adv': round(float(adv), 2),
    }


def add_family(family, ttf_name):
    path = os.path.join(FONT_DIR, family + '.json')
    data = json.load(open(path, encoding='utf-8'))
    ttf = ttf_path(ttf_name)
    added = 0
    for size in data['sizes']:
        glyphs = size['glyphs']
        missing = [cp for cp in NEED if str(cp) not in glyphs]
        if not missing:
            continue
        font = ImageFont.truetype(ttf, pixel_size(ttf, size['ascent']))
        raw = bytearray(zlib.decompress(base64.b64decode(size['alpha'])))
        atlas_w, atlas_h = size['atlasW'], size['atlasH']
        if len(raw) != atlas_w * atlas_h:
            raise SystemExit('%s %s: atlas size mismatch' % (family, size['size']))
        x = y = 0
        row_h = 0
        # start a new row under the current atlas
        y = atlas_h + GAP
        packed = []
        for cp in missing:
            g = render(font, chr(cp), size['ascent'])
            if not g:
                continue
            if x + g['w'] + GAP > atlas_w:
                x = 0
                y += row_h + GAP
                row_h = 0
            packed.append((cp, g, x, y))
            x += g['w'] + GAP
            row_h = max(row_h, g['h'])
        if not packed:
            continue
        new_h = y + row_h + GAP
        grown = bytearray(atlas_w * new_h)
        grown[:len(raw)] = raw
        for cp, g, gx, gy in packed:
            pix = g['im'].tobytes()
            for row in range(g['h']):
                dst = (gy + row) * atlas_w + gx
                src = row * g['w']
                grown[dst:dst + g['w']] = pix[src:src + g['w']]
            glyphs[str(cp)] = [gx, gy, g['w'], g['h'], g['ox'], g['oy'], g['adv']]
            added += 1
        size['atlasH'] = new_h
        size['alpha'] = base64.b64encode(zlib.compress(bytes(grown), 9)).decode('ascii')
    data['cacheKey'] = CACHE
    with open(path, 'w', encoding='utf-8', newline='\n') as out:
        json.dump(data, out, ensure_ascii=True, separators=(',', ':'))
        out.write('\n')
    print('%s: added %d glyphs' % (family, added))
    return added


def main():
    total = 0
    for family, ttf in FAMILIES.items():
        total += add_family(family, ttf)
    print('done', total)


if __name__ == '__main__':
    sys.exit(main() or 0)
